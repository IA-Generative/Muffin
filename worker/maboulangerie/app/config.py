from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class GatewaySettings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379/0"
    # Shared with the extraction worker (worker/document_process/app/config.py): the queue this worker consumes in
    # place of the layout pod.
    LAYOUT_QUEUE_NAME: str = "document_layout"
    # The queue of the tables: the same worker answers it, in place of the table pod.
    TABLE_QUEUE_NAME: str = "document_table"

    # Where the pages' images are: the bucket Maboulangerie's workers read too.
    AWS_ENDPOINT_URL: str = "http://localhost:9000"
    AWS_ACCESS_KEY_ID: str = "rustfsadmin"
    AWS_SECRET_ACCESS_KEY: str = "rustfsadmin"
    AWS_BUCKET: str = "muffin-documents"
    STORAGE_CONNECT_TIMEOUT_SECONDS: int = 10
    STORAGE_READ_TIMEOUT_SECONDS: int = 60

    # Maboulangerie's API and the key of a client (mbc_..., not a worker's mbk_...).
    MABOULANGERIE_URL: str = ""
    MABOULANGERIE_CLIENT_API_KEY: SecretStr = SecretStr("")
    # The service and the task that find the regions of an image.
    MABOULANGERIE_LAYOUT_SERVICE: str = "Layout"
    MABOULANGERIE_LAYOUT_TASK: str = "layout"
    # The service and the task that read the tables the layout found.
    MABOULANGERIE_TABLE_SERVICE: str = "Tables"
    MABOULANGERIE_TABLE_TASK: str = "recognise"
    # Pixels added around a table before it is read, so that a tight region does not cut its borders.
    MABOULANGERIE_TABLE_PADDING: int = 10
    # How long a task may take, from its creation (the wait in Maboulangerie's queue included), and how often it is
    # looked at.
    MABOULANGERIE_TASK_TIMEOUT_SECONDS: float = 5 * 60
    MABOULANGERIE_POLL_SECONDS: float = 0.5

    # Under the score or the size (pixels, on the smaller side), a region is noise and dropped; over the count, the
    # lowest scores go. Same names and defaults as the layout pod and the extraction worker.
    OCR_REGION_MIN_SCORE: float = 0.5
    OCR_REGION_MIN_PIXELS: int = 32
    OCR_MAX_REGIONS_PER_PAGE: int = 200
    # A table is kept from a lower score: a table the model does not see is a table nobody reads.
    LAYOUT_TABLE_MIN_SCORE: float = 0.3
    # Two regions of which one covers this much of the other are the same one seen twice: the better score stays.
    LAYOUT_DUPLICATE_OVERLAP: float = 0.9

    # A task waits for Maboulangerie, it computes nothing: a pool of threads runs many at once. Past the soft limit
    # the task raises (never a kill), and the visibility timeout is above it or a task still running would be handed
    # to another worker.
    TASK_SOFT_TIME_LIMIT_SECONDS: int = 6 * 60
    BROKER_VISIBILITY_TIMEOUT_SECONDS: int = 30 * 60

    model_config = SettingsConfigDict(case_sensitive=True, env_file=(".env", ".env.local"), extra="ignore")


settings = GatewaySettings()
