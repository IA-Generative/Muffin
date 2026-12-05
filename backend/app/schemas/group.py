import uuid

from pydantic import BaseModel, Field, model_validator


class GroupSyncIn(BaseModel):
    """A group as the other system has it (#453): the synchronisation sends it whole, members included."""

    name: str = Field(min_length=1)
    description: str = ""
    # Keycloak subjects. The members the other system could not tie to one are left out by the worker.
    member_ids: list[str] = Field(default_factory=list)
    # The Keycloak subject of the person who owns the group in the other system, if they are known here.
    owner_id: str | None = None
    # The group it sits in, in the other system: it is linked to it as soon as that one is copied.
    parent_external_id: str | None = None
    # The members the other system could not tie to a subject but knows by email: invited, never looked up, so they
    # join the group when they sign in, like a collection share.
    pending_emails: list[str] = Field(default_factory=list)
    # What the other system has of the group, kept whole.
    external_data: dict = Field(default_factory=dict)


class GroupSyncOut(BaseModel):
    id: uuid.UUID
    created: bool
    members_added: int
    members_removed: int
    pending_members: int = 0


class GroupCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=1000)
    # The group it sits in: the members of this one are reached by what is shared with the parent.
    parent_id: uuid.UUID | None = None


class GroupUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    # Sent as null, it takes the group out of its parent; left out, it stays where it is.
    parent_id: uuid.UUID | None = None


class GroupOut(BaseModel):
    id: uuid.UUID
    name: str
    description: str
    # Where it comes from: made here, or copied from Open WebUI (#453) - then only the synchronisation changes it.
    source: str
    # Copied, then taken over by Muffin (#595): managed here like a group made here.
    adopted: bool = False
    parent_id: uuid.UUID | None = None
    is_owner: bool
    # May rename it, delete it and manage its members: its owner or an administrator - never a copied group.
    can_manage: bool
    # People who are in it. The invitations that wait for someone to sign in are counted for those who manage it.
    member_count: int
    pending_count: int = 0


class MemberAdd(BaseModel):
    """Who to add: an email - never looked up, an invitation that turns into a member when that person signs
    in, like a collection share - or the Keycloak subject of someone, who is a member at once."""

    email: str | None = Field(default=None, min_length=3)
    user_id: str | None = Field(default=None, min_length=1)

    @model_validator(mode="after")
    def _exactly_one(self) -> "MemberAdd":
        if (self.email is None) == (self.user_id is None):
            raise ValueError("give either an email or a user_id")
        return self


class MemberOut(BaseModel):
    id: uuid.UUID
    status: str
    # A name to show - never a Keycloak subject. For an invitation, the masked email ("j***@e***.com").
    display: str
