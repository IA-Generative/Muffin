"""Taking over what was copied from Open WebUI (#595): the groups, and who owns a collection."""

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import delete, select

from app.core.security import worker_auth
from app.core.security.factory import RequestContext, get_current_user
from app.db import async_session_factory
from app.main import app
from app.models.collection import Collection
from app.models.group import Group, GroupMember

API_KEY = "test-worker-key"
HEADERS = {"X-API-Key": API_KEY}


@pytest.fixture(autouse=True)
def _worker_key(monkeypatch):
    monkeypatch.setattr(worker_auth._worker_settings, "WORKER_API_KEY", API_KEY)


@pytest.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as async_client:
        yield async_client
    app.dependency_overrides.pop(get_current_user, None)
    async with async_session_factory() as session:
        await session.execute(delete(Collection))
        await session.execute(delete(Group))
        await session.commit()


def _as(user_id: str, admin: bool = False) -> None:
    app.dependency_overrides[get_current_user] = lambda: RequestContext(
        user_id=user_id, email=f"{user_id}@example.test", roles=[], is_admin=admin
    )


async def _copy_group(client, external_id="g1", **body) -> str:
    response = await client.put(
        f"/api/internal/groups/owui/{external_id}",
        headers=HEADERS,
        json={"name": "Équipe A", "member_ids": ["julie-sub"], **body},
    )
    return response.json()["id"]


async def _copy_collection(client, external_id="kb1", owner_id="owui:o1"):
    response = await client.put(
        f"/api/internal/synced-collections/owui/{external_id}",
        headers=HEADERS,
        json={"name": "Procédures", "owner_id": owner_id, "embedding_model": "bge"},
    )
    return response.json()["id"]


# -- groups ---------------------------------------------------------------------------------------------


async def test_only_an_administrator_adopts_a_group(client):
    group_id = await _copy_group(client)
    _as("julie-sub")
    assert (await client.post(f"/api/admin/owui-sync/groups/{group_id}/adopt", json={})).status_code == 403
    assert (await client.post("/api/admin/owui-sync/groups/adopt", json={})).status_code == 403


async def test_an_adopted_group_is_managed_like_one_made_in_muffin(client):
    group_id = await _copy_group(client)
    _as("admin", admin=True)

    assert (
        await client.post(f"/api/admin/owui-sync/groups/{group_id}/adopt", json={"owner_id": "boss-sub"})
    ).json() == {"adopted": 1}

    _as("boss-sub")
    seen = (await client.get(f"/api/groups/{group_id}")).json()
    assert (seen["source"], seen["adopted"], seen["can_manage"], seen["is_owner"]) == ("owui", True, True, True)
    assert (await client.patch(f"/api/groups/{group_id}", json={"name": "Renommée"})).status_code == 200
    assert (await client.post(f"/api/groups/{group_id}/members", json={"user_id": "paul-sub"})).status_code == 201
    assert len((await client.get(f"/api/groups/{group_id}/members")).json()) == 2


async def test_a_group_cannot_be_adopted_twice_nor_a_group_of_muffin(client):
    group_id = await _copy_group(client)
    _as("admin", admin=True)
    assert (await client.post(f"/api/admin/owui-sync/groups/{group_id}/adopt", json={})).status_code == 200
    assert (await client.post(f"/api/admin/owui-sync/groups/{group_id}/adopt", json={})).status_code == 409
    own = (await client.post("/api/groups", json={"name": "À moi"})).json()
    assert (await client.post(f"/api/admin/owui-sync/groups/{own['id']}/adopt", json={})).status_code == 409


async def test_the_synchronisation_leaves_an_adopted_group_alone(client):
    group_id = await _copy_group(client)
    _as("admin", admin=True)
    await client.post(f"/api/admin/owui-sync/groups/{group_id}/adopt", json={"owner_id": "boss-sub"})
    await client.post(f"/api/groups/{group_id}/members", json={"user_id": "paul-sub"})
    await client.patch(f"/api/groups/{group_id}", json={"name": "Renommée"})

    again = await client.put(
        "/api/internal/groups/owui/g1", headers=HEADERS, json={"name": "Équipe A", "member_ids": []}
    )

    assert again.status_code == 200 and again.json()["id"] == group_id
    async with async_session_factory() as session:
        group = await session.get(Group, group_id)
        members = set(await session.scalars(select(GroupMember.user_id).where(GroupMember.group_id == group.id)))
        assert (group.name, group.owner_id) == ("Renommée", "boss-sub")
        assert members == {"julie-sub", "paul-sub"}
    # Nor does it list it among what it may delete: the other system forgetting it changes nothing here.
    assert "g1" not in (await client.get("/api/internal/groups/owui", headers=HEADERS)).json()
    assert (await client.delete("/api/internal/groups/owui/g1", headers=HEADERS)).status_code in (204, 404)
    async with async_session_factory() as session:
        assert await session.get(Group, group_id) is not None


async def test_adopting_every_group_keeps_the_owner_the_other_system_gave(client):
    owned = await _copy_group(client, "g1", owner_id="owner-sub")
    ownerless = await _copy_group(client, "g2")
    _as("admin", admin=True)

    body = (await client.post("/api/admin/owui-sync/groups/adopt", json={"owner_id": "boss-sub"})).json()

    assert body == {"adopted": 2}
    async with async_session_factory() as session:
        assert (await session.get(Group, owned)).owner_id == "owner-sub"
        assert (await session.get(Group, ownerless)).owner_id == "boss-sub"
    assert (await client.post("/api/admin/owui-sync/groups/adopt", json={})).json() == {"adopted": 0}


# -- the owner of a collection ---------------------------------------------------------------------------


async def test_an_administrator_gives_a_collection_to_someone_who_can_sign_in(client):
    collection_id = await _copy_collection(client)
    _as("julie-sub")
    assert (
        await client.put(f"/api/admin/owui-sync/collections/{collection_id}/owner", json={"owner_id": "julie-sub"})
    ).status_code == 403

    _as("admin", admin=True)
    response = await client.put(
        f"/api/admin/owui-sync/collections/{collection_id}/owner", json={"owner_id": "julie-sub"}
    )

    assert response.json() == {"id": collection_id, "owner_id": "julie-sub"}
    async with async_session_factory() as session:
        assert (await session.get(Collection, collection_id)).owner_id == "julie-sub"


async def test_the_synchronisation_does_not_give_the_collection_back_to_nobody(client):
    collection_id = await _copy_collection(client)
    _as("admin", admin=True)
    await client.put(f"/api/admin/owui-sync/collections/{collection_id}/owner", json={"owner_id": "julie-sub"})

    await _copy_collection(client, owner_id="owui:o1")
    async with async_session_factory() as session:
        assert (await session.get(Collection, collection_id)).owner_id == "julie-sub"

    # An owner that has a Keycloak subject is the other system's word, as before.
    await _copy_collection(client, owner_id="kc-new")
    async with async_session_factory() as session:
        assert (await session.get(Collection, collection_id)).owner_id == "kc-new"


async def test_only_a_copied_collection_changes_hands_this_way(client):
    _as("admin", admin=True)
    made = (await client.post("/api/collections", json={"name": "À moi"})).json()
    assert (
        await client.put(f"/api/admin/owui-sync/collections/{made['id']}/owner", json={"owner_id": "x"})
    ).status_code == 404
