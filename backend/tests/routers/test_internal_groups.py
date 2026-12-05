"""The groups copied from Open WebUI (#453): written by the worker, and what puts a member in them."""

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import delete, select

from app.core.security import factory, worker_auth
from app.core.security.factory import RequestContext, get_current_user
from app.db import async_session_factory
from app.main import app
from app.models.collection import Collection, CollectionShare, ShareStatus, ShareSubjectType
from app.models.group import Group, GroupMember
from app.repositories.collection_repository import CollectionRepository
from app.repositories.group_repository import GroupRepository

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
        await session.execute(delete(Group))
        await session.commit()


async def _members(group_id) -> set[str]:
    async with async_session_factory() as session:
        return set(await session.scalars(select(GroupMember.user_id).where(GroupMember.group_id == group_id)))


async def _put(client, external_id="g1", **body):
    return await client.put(
        f"/api/internal/groups/owui/{external_id}", headers=HEADERS, json={"name": "Équipe A", "member_ids": [], **body}
    )


async def test_the_worker_key_is_required(client):
    assert (await client.put("/api/internal/groups/owui/g1", json={"name": "x"})).status_code == 401


async def test_a_new_group_is_created_with_its_members(client):
    response = await _put(client, member_ids=["sub-1", "sub-2"])

    assert response.status_code == 200
    body = response.json()
    assert (body["created"], body["members_added"], body["members_removed"]) == (True, 2, 0)
    assert await _members(body["id"]) == {"sub-1", "sub-2"}


async def test_syncing_again_makes_no_change(client):
    first = (await _put(client, member_ids=["sub-1"])).json()
    second = (await _put(client, member_ids=["sub-1"])).json()

    assert second["id"] == first["id"]
    assert (second["created"], second["members_added"], second["members_removed"]) == (False, 0, 0)


async def test_members_follow_the_other_system(client):
    first = (await _put(client, member_ids=["sub-1", "sub-2"])).json()
    second = (await _put(client, name="Équipe A2", member_ids=["sub-2", "sub-3"])).json()

    assert (second["members_added"], second["members_removed"]) == (1, 1)
    assert await _members(first["id"]) == {"sub-2", "sub-3"}
    async with async_session_factory() as session:
        assert (await session.get(Group, first["id"])).name == "Équipe A2"


async def test_the_groups_made_in_muffin_are_not_the_synchronisations_to_write(client):
    response = await client.put("/api/internal/groups/muffin/g1", headers=HEADERS, json={"name": "x"})
    assert response.status_code == 400


async def test_listing_and_dropping_the_copies(client):
    await _put(client, "g1")
    await _put(client, "g2")

    assert sorted((await client.get("/api/internal/groups/owui", headers=HEADERS)).json()) == ["g1", "g2"]
    assert (await client.delete("/api/internal/groups/owui/g1", headers=HEADERS)).status_code == 204
    assert (await client.delete("/api/internal/groups/owui/g1", headers=HEADERS)).status_code == 404
    assert (await client.get("/api/internal/groups/owui", headers=HEADERS)).json() == ["g2"]


async def test_a_member_has_the_group_next_to_those_of_their_token(client, monkeypatch):
    group_id = (await _put(client, member_ids=["sub-1"])).json()["id"]
    token = RequestContext(user_id="sub-1", email="", roles=[], is_admin=False, groups=["/muffin-dev-team"])
    monkeypatch.setattr(factory, "TokenVerifier", lambda request: token)

    async with async_session_factory() as session:
        user = await get_current_user(context=factory.get_token_identity(None), db=session)

    assert user.groups == ["/muffin-dev-team", group_id]


async def test_a_collection_shared_with_a_copied_group_reaches_its_members(client):
    group_id = (await _put(client, member_ids=["sub-1"])).json()["id"]
    async with async_session_factory() as session:
        collection = Collection(owner_id="owner", name="Shared")
        session.add(collection)
        await session.flush()
        session.add(
            CollectionShare(
                collection_id=collection.id,
                subject_type=ShareSubjectType.GROUP,
                status=ShareStatus.ACTIVE,
                subject_id=group_id,
                display_hint="Équipe A",
            )
        )
        await session.commit()
        collections = CollectionRepository(session)
        member_groups = await GroupRepository(session).group_ids_of("sub-1")

        assert await collections.get_accessible(collection.id, "sub-1", member_groups) is not None
        assert await collections.get_accessible(collection.id, "sub-2", []) is None
        await session.execute(delete(Collection))
        await session.commit()


# --- what the copy keeps of the group ---


async def _group(group_id) -> Group:
    async with async_session_factory() as session:
        return await session.get(Group, group_id)


async def test_the_owner_and_everything_the_other_system_had_are_kept(client):
    data = {"permissions": {"chat": {"file_upload": True}}, "created_at": 1700000000, "user_id": "owui-user-1"}
    body = (await _put(client, owner_id="kc-owner", external_data=data)).json()

    group = await _group(body["id"])
    assert (group.owner_id, group.external_data) == ("kc-owner", data)

    # The owner sees the group (it is theirs in the other system) but cannot change it here.
    app.dependency_overrides[get_current_user] = lambda: RequestContext(
        user_id="kc-owner", email="", roles=[], is_admin=False
    )
    seen = (await client.get(f"/api/groups/{body['id']}")).json()
    assert (seen["is_owner"], seen["can_manage"]) == (True, False)


async def test_a_copied_group_goes_under_its_parent_whichever_is_copied_first(client):
    child = (await _put(client, "child", name="Finance", parent_external_id="parent")).json()
    assert (await _group(child["id"])).parent_id is None

    parent = (await _put(client, "parent", name="Direction")).json()
    assert str((await _group(child["id"])).parent_id) == parent["id"]

    # Copied in the other order, the link is made at once; and it follows when the other system moves the group.
    other = (await _put(client, "other", name="Autre")).json()
    await _put(client, "child", name="Finance", parent_external_id="other")
    assert str((await _group(child["id"])).parent_id) == other["id"]
    await _put(client, "child", name="Finance")
    assert (await _group(child["id"])).parent_id is None


async def test_groups_that_loop_in_the_other_system_do_not_loop_here(client):
    a = (await _put(client, "a", parent_external_id="b")).json()
    b = (await _put(client, "b", parent_external_id="a")).json()
    parents = {(await _group(a["id"])).parent_id, (await _group(b["id"])).parent_id}
    assert None in parents


async def test_a_member_known_by_email_only_is_invited_and_joins_when_they_sign_in(client):
    from app.routers.auth import _resolve_pending_shares

    body = (await _put(client, member_ids=["sub-1"], pending_emails=["Julie@Example.com"])).json()
    assert body["pending_members"] == 1
    again = (await _put(client, member_ids=["sub-1"], pending_emails=["julie@example.com"])).json()
    assert (again["members_added"], again["members_removed"]) == (0, 0)

    async with async_session_factory() as session:
        pending = list(await session.scalars(select(GroupMember).where(GroupMember.status == "pending")))
        assert [member.display_hint for member in pending] == ["j***@e***.c***"]
        await _resolve_pending_shares(session, {"user_id": "julie-sub", "email": "julie@example.com", "groups": []})
    assert await _members(body["id"]) == {"sub-1", "julie-sub"}


async def test_an_invitation_gone_from_the_other_system_is_withdrawn(client):
    body = (await _put(client, pending_emails=["a@example.com", "b@example.com"])).json()
    await _put(client, pending_emails=["a@example.com"])
    async with async_session_factory() as session:
        count = len(list(await session.scalars(select(GroupMember).where(GroupMember.group_id == body["id"]))))
    assert count == 1


async def test_a_member_who_signed_in_stays_while_the_other_system_still_has_their_email(client):
    from app.routers.auth import _resolve_pending_shares

    body = (await _put(client, member_ids=["sub-1"], pending_emails=["julie@example.com"])).json()
    async with async_session_factory() as session:
        await _resolve_pending_shares(session, {"user_id": "julie-sub", "email": "julie@example.com", "groups": []})
        await session.commit()

    again = (await _put(client, member_ids=["sub-1"], pending_emails=["julie@example.com"])).json()

    # Not removed to be invited a second time.
    assert (again["members_added"], again["members_removed"]) == (0, 0)
    assert await _members(body["id"]) == {"sub-1", "julie-sub"}
    async with async_session_factory() as session:
        pending = list(await session.scalars(select(GroupMember).where(GroupMember.status == "pending")))
    assert pending == []

    # Gone from the other system, they are out.
    await _put(client, member_ids=["sub-1"], pending_emails=[])
    assert await _members(body["id"]) == {"sub-1"}
