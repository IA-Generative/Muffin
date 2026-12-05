from pydantic_settings import BaseSettings, SettingsConfigDict


class McpSettings(BaseSettings):
    """The MCP search tools (#467): what a call uses when it does not say, and the most it may ask for."""

    # The chat model that splits a question into sub-questions. Empty: the hub's first chat model, like a pipeline
    # step with no model configured.
    MCP_SEARCH_MODEL: str = ""
    # Defaults of `search`...
    MCP_SEARCH_MAX_SUB_QUERIES: int = 4
    MCP_SEARCH_MAX_COLLECTIONS: int = 3
    MCP_SEARCH_LIMIT: int = 5
    # ...and the ceilings no call goes over, whatever it asks.
    MCP_SEARCH_MAX_SUB_QUERIES_CEILING: int = 8
    MCP_SEARCH_MAX_COLLECTIONS_CEILING: int = 10
    MCP_SEARCH_LIMIT_CEILING: int = 20
    # The conversation summary a call may send along (#602): what is kept of it, the end - the latest - of it.
    MCP_CONTEXT_MAX_CHARS: int = 4000
    # `ask`: the chat model that writes the answer (empty: that of `search`), and how many sources it is given.
    MCP_ASK_MODEL: str = ""
    MCP_ASK_MAX_SOURCES: int = 12
    MCP_ASK_MAX_SOURCES_CEILING: int = 30
    # `list_collections` and `list_documents` (#602): how many a call gets by default, and the most it may ask for;
    # how much of a document's summary a listing shows.
    MCP_LIST_LIMIT: int = 50
    MCP_LIST_LIMIT_CEILING: int = 200
    MCP_SUMMARY_PREVIEW_CHARS: int = 600
    # `read_document`: how much text a call returns by default, and the most it may ask for.
    MCP_READ_MAX_CHARS: int = 20000
    MCP_READ_MAX_CHARS_CEILING: int = 50000
    # `suggest_collections`.
    MCP_SUGGEST_LIMIT: int = 5
    MCP_SUGGEST_LIMIT_CEILING: int = 20

    model_config = SettingsConfigDict(case_sensitive=True, env_file=(".env", ".env.local"), extra="ignore")
