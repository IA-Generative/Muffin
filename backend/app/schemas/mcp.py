import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class SuggestedCollection(BaseModel):
    """A collection that looks relevant to a question."""

    id: uuid.UUID
    name: str
    path: list[str] = Field(description="Names from the top of the tree down to the collection that you may read")
    description: str
    score: float = Field(description="How close the collection's description is to the question, higher is closer")
    url: str = Field(description="Where to open the collection in Muffin")


class SuggestedCollections(BaseModel):
    query: str
    collections: list[SuggestedCollection]


class SearchSource(BaseModel):
    """One passage found: what it is, where it comes from and how close it is to the question."""

    kind: Literal["chunk", "qa", "summary"] = Field(
        description="A passage of a document, a question already answered about it, or the summary of the document"
    )
    text: str = Field(description="The passage, the question with its answer, or the summary")
    score: float = Field(description="Cosine similarity with the question, comparable across collections")
    rerank_score: float | None = Field(
        default=None,
        description="What the reranking model rated the passage for the question, when the search was reranked: the "
        "sources are then in the order of this rating, `score` staying the cosine",
    )
    document_id: uuid.UUID | None = Field(description="None for a question about the collection as a whole")
    document_name: str | None
    page: int | None = Field(description="The first page the passage is on, when it is known")
    collection_id: uuid.UUID
    collection_name: str
    url: str = Field(description="Where to open the document in Muffin, or its collection when it has no document")


class SubQueryResult(BaseModel):
    text: str = Field(description="The sub-question")
    collections: list[SuggestedCollection] = Field(description="The collections searched for it")
    sources: list[SearchSource] = Field(description="Best first")


class SearchResult(BaseModel):
    query: str
    model: str | None = Field(description="The model that split the question, None if it was not split")
    sub_queries: list[SubQueryResult]


class AskSource(SearchSource):
    """A source the answer was written from: `number` is what the answer's [n] marks point to."""

    number: int = Field(description="The n of [n] in the answer")


class AskSubQuery(BaseModel):
    text: str = Field(description="The sub-question")
    collections: list[SuggestedCollection] = Field(description="The collections searched for it")


class AskResult(BaseModel):
    query: str
    answer: str | None = Field(
        description="The answer, written from the sources only and pointing to them as [n]; None when they do not "
        "contain it"
    )
    sources: list[AskSource] = Field(description="What the answer was written from, best first: [n] points here")
    sub_queries: list[AskSubQuery]
    model: str | None = Field(description="The model that split the question, None if it was not split")
    answer_model: str | None = Field(description="The model that wrote the answer, None if none was asked")


class CollectionInfo(BaseModel):
    """A collection you can read, as it is listed."""

    id: uuid.UUID
    name: str
    path: list[str] = Field(description="Names from the top of the tree down to the collection that you may read")
    description: str
    parent_id: uuid.UUID | None = Field(
        description="The collection it is in, None at the top or when you may not read it"
    )
    source: str = Field(description="`muffin`, or `owui` for a collection copied from Open WebUI")
    external_id: str | None = Field(description="Its id in the system it was copied from")
    document_count: int
    url: str = Field(description="Where to open the collection in Muffin")


class CollectionList(BaseModel):
    total: int = Field(description="How many collections match, of which `collections` is a slice")
    collections: list[CollectionInfo]


class DocumentInfo(BaseModel):
    id: uuid.UUID
    name: str
    type: Literal["file", "url"]
    status: Literal["pending", "indexing", "indexed", "error"]
    external_id: str | None = Field(description="Its id in the system it was copied from, `<knowledge base>/<file>`")
    summary: str | None = Field(description="The start of its summary, None when it has none")
    created_at: datetime
    url: str = Field(description="Where to open the document in Muffin")


class DocumentList(BaseModel):
    collection_id: uuid.UUID
    collection_name: str
    total: int = Field(description="How many documents the collection has, of which `documents` is a slice")
    documents: list[DocumentInfo]


class DocumentPageText(BaseModel):
    page_number: int
    text: str


class DocumentText(BaseModel):
    """The text of a document, from a page on, as much as a call returns."""

    document_id: uuid.UUID
    name: str
    collection_id: uuid.UUID
    status: Literal["pending", "indexing", "indexed", "error"]
    summary: str | None
    url: str
    total_pages: int
    pages: list[DocumentPageText]
    next_page: int | None = Field(
        description="Where to go on reading, with `next_offset`: the page, None when the text is all there"
    )
    next_offset: int | None = Field(
        description="Characters of `next_page` already given: to go on, call again with this page and this offset"
    )
