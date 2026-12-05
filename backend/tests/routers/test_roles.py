"""The two roles, admin and user: who gives them, and what an administrator given here can do."""

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import delete

from app.core.security.factory import RequestContext, get_current_user
from app.db import async_session_factory
from app.main import app
from app.models.role import UserRole
from app.models.token_usage import UserProfile
from app.repositories.role_repository import RoleRepository


@pytest.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as async_client:
        yield async_client
    async with async_session_factory() as session:
        await session.execute(delete(UserRole))
        await session.execute(delete(UserProfile))
        await session.commit()
    app.dependency_overrides.pop(get_current_user, None)


def _as(user_id: str, *, admin: bool = False) -> None:
    app.dependency_overrides[get_current_user] = lambda: RequestContext(
        user_id=user_id, email=f"{user_id}@example.com", roles=[], is_admin=admin
    )


async def test_a_user_cannot_list_or_give_roles(client):
    _as("alice")
    assert (await client.get("/api/roles/users")).status_code == 403
    assert (await client.put("/api/roles/users/bob", json={"role": "admin"})).status_code == 403


async def test_an_administrator_makes_another_person_an_administrator_then_a_user_again(client):
    _as("root", admin=True)
    assert (await client.put("/api/roles/users/bob", json={"role": "admin"})).status_code == 204
    async with async_session_factory() as session:
        assert await RoleRepository(session).is_admin("bob")

    rows = (await client.get("/api/roles/users")).json()
    assert [(row["user_id"], row["role"]) for row in rows] == [("bob", "admin")]

    assert (await client.put("/api/roles/users/bob", json={"role": "user"})).status_code == 204
    async with async_session_factory() as session:
        assert not await RoleRepository(session).is_admin("bob")


async def test_the_people_who_signed_in_are_listed_as_users_by_default(client):
    async with async_session_factory() as session:
        session.add(UserProfile(user_id="carol", display="Carol", email="carol@example.com"))
        await session.commit()
    _as("root", admin=True)
    rows = (await client.get("/api/roles/users")).json()
    assert rows == [{"user_id": "carol", "display": "Carol", "email": "carol@example.com", "role": "user"}]


async def test_nobody_changes_their_own_role(client):
    _as("root", admin=True)
    assert (await client.put("/api/roles/users/root", json={"role": "user"})).status_code == 409


async def test_a_role_that_does_not_exist_is_refused(client):
    _as("root", admin=True)
    assert (await client.put("/api/roles/users/bob", json={"role": "reader"})).status_code == 422
