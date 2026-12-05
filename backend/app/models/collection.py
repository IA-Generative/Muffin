import enum
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class ShareSubjectType(enum.StrEnum):
    USER = "user"
    GROUP = "group"


class SharePermission(enum.StrEnum):
    """What a share lets the person do: read the collection, or also change it (#454). A share always lets
    them read."""

    READ = "read"
    WRITE = "write"


class ShareStatus(enum.StrEnum):
    # Created from an email/group identifier the backend never confirmed against Keycloak (no
    # live lookup - see app/core/sharing.py) - resolved to ACTIVE the next time a matching
    # user logs in, never by anything the owner who created it can observe.
    PENDING = "pending"
    ACTIVE = "active"


class CollectionVisibility(enum.StrEnum):
    PRIVATE = "private"
    PUBLIC = "public"


class ChunkingStrategy(enum.StrEnum):
    PARAGRAPH = "paragraph"
    FIXED = "fixed"
    SEMANTIC = "semantic"
    LLM = "llm"


class Collection(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "collections"

    # Keycloak subject (sub) claim; a collection always has exactly one owner.
    owner_id: Mapped[str] = mapped_column(String, index=True, nullable=False)
    # Made here, or copied from Open WebUI (#453) - then external_id is the id it has there.
    source: Mapped[str] = mapped_column(String(16), nullable=False, default="muffin", server_default="muffin")
    external_id: Mapped[str | None] = mapped_column(String, nullable=True)
    # When Muffin took the collection over (#462): from then on it is a collection like any other, whatever its origin.
    # `source` and `external_id` stay, as the memory of where it came from.
    adopted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    # For a copy (#453): when the synchronisation last brought it up to date, and what it found wrong with the vectors
    # of the other system (#466).
    synced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    sync_problems: Mapped[list[str] | None] = mapped_column(JSONB, nullable=True)
    # What the other system had of a copy, whole, so that nothing is lost by copying it, and the dates it gave it:
    # `created_at` and `updated_at` stay those of the row here; the columns are what Muffin uses, this is the rest.
    external_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    external_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    external_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    visibility: Mapped[CollectionVisibility] = mapped_column(
        Enum(CollectionVisibility, name="collection_visibility"),
        nullable=False,
        default=CollectionVisibility.PRIVATE,
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False, default="")
    description_updated_by: Mapped[str | None] = mapped_column(String, nullable=True)
    description_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    tags_updated_by: Mapped[str | None] = mapped_column(String, nullable=True)
    tags_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    # Temporary collections (§ conv-files) are auto-created lazily on the first file uploaded
    # directly into a conversation (never by the user explicitly) - excluded from the normal
    # collections list and auto-pinned to that conversation's runs instead. is_temporary is
    # redundant with conversation_id being non-NULL, but kept as its own column: filtering
    # `WHERE is_temporary` reads clearer than `WHERE conversation_id IS NOT NULL` at call sites,
    # and it's the one invariant this model can enforce in Python if the two ever needed to
    # diverge (they don't today).
    is_temporary: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="false")
    conversation_id: Mapped[uuid.UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("conversations.id", ondelete="CASCADE"), nullable=True, unique=True
    )
    # Sub-collections (#213): NULL for a root collection. Unlimited depth; a child is a full
    # collection of its own (documents, index, settings) and always has its parent's owner.
    # Deleting a parent deletes its whole subtree at the database level (ON DELETE CASCADE) -
    # no ORM `children` relationship on purpose, so the ORM never tries to load or null out a
    # potentially large subtree itself. The rules the database can't express (no cycle, same
    # owner, never temporary) live in CollectionHierarchyService.
    parent_id: Mapped[uuid.UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("collections.id", ondelete="CASCADE"), nullable=True, index=True
    )

    tags: Mapped[list["CollectionTag"]] = relationship(back_populates="collection", cascade="all, delete-orphan")
    shares: Mapped[list["CollectionShare"]] = relationship(back_populates="collection", cascade="all, delete-orphan")
    settings: Mapped["CollectionSettings"] = relationship(
        back_populates="collection", cascade="all, delete-orphan", uselist=False
    )
    documents: Mapped[list["Document"]] = relationship(  # noqa: F821
        back_populates="collection", cascade="all, delete-orphan", foreign_keys="Document.collection_id"
    )
    qa_pairs: Mapped[list["QaPair"]] = relationship(  # noqa: F821
        back_populates="collection", cascade="all, delete-orphan"
    )
    entities: Mapped[list["Entity"]] = relationship(  # noqa: F821
        back_populates="collection", cascade="all, delete-orphan"
    )
    relations: Mapped[list["Relation"]] = relationship(  # noqa: F821
        back_populates="collection", cascade="all, delete-orphan"
    )
    evaluation_runs: Mapped[list["EvaluationRun"]] = relationship(  # noqa: F821
        back_populates="collection", cascade="all, delete-orphan"
    )
    conversation: Mapped["Conversation | None"] = relationship(  # noqa: F821
        back_populates="temporary_collection", foreign_keys=[conversation_id]
    )

    @property
    def is_copied(self) -> bool:
        """A copy of a collection of another system that Muffin has not taken over (#462): its chunks are that system's,
        in its own Qdrant, and the synchronisation keeps it what that system has."""
        return self.source != "muffin" and self.adopted_at is None

    @property
    def is_adopted(self) -> bool:
        return self.source != "muffin" and self.adopted_at is not None

    __table_args__ = (
        # One "holding" temporary collection per user (§122's standalone Filing-page upload,
        # get_or_create_personal_holding) - a temporary collection with no conversation at all,
        # unlike the per-conversation ones (§88). The plain `unique=True` on conversation_id
        # above doesn't help here: standard SQL UNIQUE treats every NULL as distinct, so it
        # would happily let a second holding collection slip in for the same owner.
        Index(
            "uq_collections_owner_holding",
            "owner_id",
            unique=True,
            postgresql_where=(is_temporary.is_(True)) & (conversation_id.is_(None)),
        ),
        # The one cycle the database can rule out on its own (a collection as its own parent);
        # longer cycles need the subtree, see CollectionHierarchyService.set_parent.
        CheckConstraint("parent_id IS NULL OR parent_id <> id", name="ck_collections_not_own_parent"),
        # A temporary collection is conversation/holding-scoped and never part of a hierarchy.
        CheckConstraint("NOT (is_temporary AND parent_id IS NOT NULL)", name="ck_collections_temporary_has_no_parent"),
        # One copy per collection of the other system (#453); what is made in Muffin has no external id.
        Index(
            "uq_collections_source_external_id",
            "source",
            "external_id",
            unique=True,
            postgresql_where=text("external_id IS NOT NULL"),
        ),
    )


class CollectionTag(Base):
    __tablename__ = "collection_tags"

    collection_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("collections.id", ondelete="CASCADE"), primary_key=True)
    tag: Mapped[str] = mapped_column(String, primary_key=True)

    collection: Mapped["Collection"] = relationship(back_populates="tags")


class CollectionShare(UUIDMixin, TimestampMixin, Base):
    """A collection shared with a person or a group (Keycloak user sub or group id).

    Created PENDING from an email/group identifier the backend never looked up against Keycloak
    (see app/core/sharing.py) - only invited_identifier_hash is set, subject_id is NULL. Promoted
    to ACTIVE (subject_id filled with the Keycloak sub/group id, invited_identifier_hash cleared)
    the next time a user whose token claims hash to the same value logs in."""

    __tablename__ = "collection_shares"

    collection_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("collections.id", ondelete="CASCADE"), index=True, nullable=False
    )
    subject_type: Mapped[ShareSubjectType] = mapped_column(
        Enum(ShareSubjectType, name="share_subject_type"), nullable=False
    )
    status: Mapped[ShareStatus] = mapped_column(
        Enum(ShareStatus, name="share_status"), nullable=False, default=ShareStatus.PENDING, index=True
    )
    permission: Mapped[str] = mapped_column(
        String(16), nullable=False, default=SharePermission.READ, server_default="read"
    )
    # Keycloak sub (subject_type=user) or group id/path (subject_type=group) - NULL until resolved.
    subject_id: Mapped[str | None] = mapped_column(String, nullable=True)
    # HMAC-SHA256 of the normalized email/group identifier the owner typed - NULL once ACTIVE.
    invited_identifier_hash: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    # The hash of the email the synchronisation made this share for, kept after the person signed in (unlike the one
    # above): the next synchronisation still finds it again, and does not drop it to invite the person a second time.
    origin_identifier_hash: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    # Non-reversible display hint (e.g. "j***@e***.com") computed once at creation time from what
    # the owner just typed in that same request - never reconstituted from the hash afterwards.
    display_hint: Mapped[str] = mapped_column(String, nullable=False)

    collection: Mapped["Collection"] = relationship(back_populates="shares")

    __table_args__ = (
        # Prevents a second pending invitation for the same not-yet-resolved identifier. NULLs
        # (every ACTIVE row, once invited_identifier_hash is cleared) are never considered equal
        # to each other by Postgres, so this only ever constrains PENDING rows against each other.
        UniqueConstraint(
            "collection_id", "subject_type", "invited_identifier_hash", name="uq_collection_share_pending_identifier"
        ),
        # Prevents a duplicate ACTIVE share once resolved. Same NULL-distinct reasoning lets many
        # PENDING rows (subject_id NULL) coexist without tripping this one.
        UniqueConstraint("collection_id", "subject_type", "subject_id", name="uq_collection_share_active_subject"),
    )


class CollectionSettings(Base):
    """One-to-one: chunking/embedding parameters and pipeline instructions for a collection."""

    __tablename__ = "collection_settings"

    collection_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("collections.id", ondelete="CASCADE"), primary_key=True)
    chunking_strategy: Mapped[ChunkingStrategy] = mapped_column(
        Enum(ChunkingStrategy, name="chunking_strategy"),
        nullable=False,
        # A model decides where the chunks begin (worker/document_process's app/chunking.py): cut along
        # what the text says rather than where its blank lines are. A collection with no chat model
        # available is cut by paragraph all the same.
        default=ChunkingStrategy.LLM,
    )
    chunk_size: Mapped[int] = mapped_column(Integer, nullable=False, default=500)
    chunk_overlap: Mapped[int] = mapped_column(Integer, nullable=False, default=50)
    # The model the user chose. The vectors in the collection's index may still be another one's
    # until the index is rebuilt (#12): see index_embedding_model.
    embedding_model: Mapped[str] = mapped_column(String, nullable=False)
    # The model the vectors of the active index were made with, when it differs from embedding_model
    # (the user picked another model and the index hasn't been rebuilt yet) - None otherwise. Queries
    # and new vectors use it, so search keeps working on the old index until the new one replaces it.
    index_embedding_model: Mapped[str | None] = mapped_column(String, nullable=True)
    reindex_required: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    instructions_qa: Mapped[str] = mapped_column(Text, nullable=False, default="")
    instructions_extraction: Mapped[str] = mapped_column(Text, nullable=False, default="")
    instructions_chunking: Mapped[str] = mapped_column(Text, nullable=False, default="")
    instructions_tagging: Mapped[str] = mapped_column(Text, nullable=False, default="")
    instructions_summary: Mapped[str] = mapped_column(Text, nullable=False, default="")
    # Chat model used for each generation step - {"qa": "...", "extraction":
    # "...", "chunking": "...", "tagging": "...", "summary": "..."}. Each key
    # is None until the user picks one; the caller (worker task) defaults to
    # the first model GET /api/models returns rather than hardcoding one here.
    generation_models: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    # Sliding-window params for the steps that read several pages of a
    # document at once instead of one chunk at a time - summary (map-reduce),
    # QA generation, entity/relation extraction, and semantic chunking. Flat
    # dict (not nested per step) so a partial update can merge by top-level
    # key the same way generation_models does; missing keys fall back to
    # PipelineWindowsOut's defaults, see app/schemas/collection.py.
    pipeline_windows: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    # What describes the images and the tables of a scanned page (#411): "local" is the vision pod's Florence-2,
    # "openai" a multimodal chat model of the hub (caption_model, or the hub's first chat model when unset).
    caption_engine: Mapped[str] = mapped_column(String(16), nullable=False, default="local", server_default="local")
    caption_model: Mapped[str | None] = mapped_column(String, nullable=True)
    # Whether a search over this collection has its passages read again with the question by the reranking model
    # (#511). Off by default; has no effect while no reranking service is configured.
    rerank_enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="false")

    collection: Mapped["Collection"] = relationship(back_populates="settings")
