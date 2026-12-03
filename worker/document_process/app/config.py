from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class WorkerSettings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379/0"
    # The queues of this image (#291), each consumed by its own pod - started with `-Q`, see
    # docker-compose.yaml and the Helm values. Names shared with the backend's app/core/tasks.py.
    # Extraction (CPU: OCR, parsing, fetching a URL), prefork. A document a ZIP import created is sent
    # with a low priority (the backend's BULK_PRIORITY): Redis keeps it in a list of its own that the
    # worker only reads once the normal one is empty - a file someone just dropped never waits behind
    # a 2000-file archive.
    EXTRACTION_QUEUE_NAME: str = "document_extraction"
    # Enrichment (network: embeddings and LLM calls), a pool of threads.
    ENRICHMENT_QUEUE_NAME: str = "document_enrichment"
    # Long I/O jobs, with the index rebuilds: reading a ZIP into documents (#223).
    IMPORT_QUEUE_NAME: str = "document_import"
    # The blue/green index rebuilds (#12) - must match INDEX_REBUILD_QUEUE on the backend.
    REBUILD_QUEUE_NAME: str = "index_rebuild"
    # The single queue every task used before #291: still consumed by the extraction pod for one
    # release, so what was queued before the deploy is not lost. To remove after.
    LEGACY_QUEUE_NAME: str = "document_processing"

    # Extraction of the scanned pages by layout analysis, one pod per model (see app/ocr/). Worker-only
    # queues: unlike the ones above, the backend never sends to them.
    LAYOUT_QUEUE_NAME: str = "document_layout"
    OCR_QUEUE_NAME: str = "document_ocr"
    TABLE_QUEUE_NAME: str = "document_table"
    VISION_QUEUE_NAME: str = "document_vision"

    BACKEND_API_URL: str = "http://localhost:8000"
    WORKER_API_KEY: str = ""

    AWS_ENDPOINT_URL: str = "http://localhost:9000"
    AWS_ACCESS_KEY_ID: str = "rustfsadmin"
    AWS_SECRET_ACCESS_KEY: str = "rustfsadmin"
    AWS_BUCKET: str = "muffin-documents"

    # Tesseract language code (ISO 639-2). "fra" covers French by default;
    # override per-deployment if most documents are in another language.
    OCR_LANGUAGE: str = "fra"
    # What reads a scanned page: "tesseract" (liteparse's own OCR, the default) or "layout" (the OCR pods).
    OCR_ENGINE: Literal["tesseract", "layout"] = "tesseract"
    # Who reads the text of the regions of a scanned page (OCR_ENGINE=layout): the ocr pod ("pod") or the OCR service of
    # Maboulangerie ("maboulangerie", app/ocr/maboulangerie.py). The layout and the tables stay with their pods.
    OCR_READER: Literal["pod", "maboulangerie"] = "pod"
    # Maboulangerie's API, and the key of a client (mbc_..., not a worker's mbk_...). The service and the task that read
    # a page: the OCR is one service with a task for each step.
    MABOULANGERIE_URL: str = ""
    MABOULANGERIE_CLIENT_API_KEY: SecretStr = SecretStr("")
    MABOULANGERIE_OCR_SERVICE: str = "OCR"
    MABOULANGERIE_OCR_TASK: str = "ocr"
    # The score under which Maboulangerie drops a box of text.
    MABOULANGERIE_OCR_MIN_SCORE: float = 0.5
    # The DPI the pages handed to the OCR pods are rendered at.
    OCR_PAGE_DPI: int = 200
    # Which regions of a page are kept: under the score or the size (in pixels, on the smaller side), a
    # region is dropped as noise; over the count, the lowest scores go.
    OCR_REGION_MIN_SCORE: float = 0.5
    OCR_REGION_MIN_PIXELS: int = 32
    OCR_MAX_REGIONS_PER_PAGE: int = 200
    # A page is read by the OCR pods (OCR_ENGINE=layout) when liteparse says it was scanned or its text is garbled,
    # or when it has fewer than this many characters of native text and images on it (a blank page is not sent).
    OCR_SCANNED_MIN_CHARS: int = 20
    # Pages of a document in the pods' hands at once - a page's layout then its text. The extraction task waits for
    # them: the queue of a pod never holds more than this of a document, like PARSE_WINDOW for the ranges.
    OCR_PAGE_WINDOW: int = 4
    # How long one step of a page (the layout, then the text) may take, from its sending - the wait in the queue
    # included, behind the pages of other documents. Past it, the page falls back on liteparse's own OCR.
    OCR_STAGE_TIMEOUT_SECONDS: int = 15 * 60
    OCR_POLL_SECONDS: float = 0.5
    # Until the table pod exists (#410), a table's cells are not read by anyone: read as text, one line to a line, so
    # that a scanned page with a table does not lose it. Off once tables are read as tables.
    OCR_READ_TABLES_AS_TEXT: bool = True
    # A table the table pod read scores at least this to be kept as reliable; under it, it is kept all the same, and
    # said to be doubtful (the structure of a borderless table read wrong scored 0.49, the right ones 1.0 and 0.999).
    OCR_TABLE_MIN_SCORE: float = 0.6
    # The images and the tables of a scanned page are described while it is read (#411), by what the collection chose
    # (its caption_engine): the vision pod (Florence-2, "local") or a model of the hub that reads images ("openai").
    # Without the pod deployed (false), the local engine describes nothing - the page is read as before.
    VISION_POD_ENABLED: bool = False
    # An image is described when its smaller side is at least this many pixels of the page (a rule, a bullet or a
    # stamp is not worth a description), and only the CAPTION_MAX_PER_PAGE biggest of a page are. The document's cap
    # is counted by extraction task: a long PDF is extracted by ranges of pages, each its own count.
    CAPTION_MIN_PIXELS: int = 96
    CAPTION_MAX_PER_PAGE: int = 5
    CAPTION_MAX_PER_DOCUMENT: int = 50
    # A table read as a table is described too (its marker says what it is about).
    CAPTION_TABLES: bool = True
    # Florence-2 answers in English: the descriptions are translated by the pipeline's model. Off, they stay English.
    CAPTION_TRANSLATE: bool = True
    # A description is short in the page's text: cut here, at a word.
    CAPTION_MAX_CHARS: int = 600
    # How long the descriptions of a page may take. Past it, the page is kept without them - it is not read again.
    CAPTION_STAGE_TIMEOUT_SECONDS: int = 5 * 60
    # Descriptions asked of the hub at once, for the "openai" engine.
    CAPTION_HUB_CONCURRENCY: int = 4
    CAPTION_HUB_MAX_TOKENS: int = 300
    # Part of the extraction's fingerprint (#300): raise it when the models of the pods change (the pods hold
    # the models, not this worker), or a file extracted with the former ones would be taken for extracted with the
    # new.
    OCR_PIPELINE_VERSION: str = "1"
    # Where the models are in the image of a pod (read-only: nothing is downloaded when it runs).
    MODELS_DIR: str = "/models"
    # The soft limit of a page's task in each pod - an exception raised in it, never a kill (#294).
    LAYOUT_TASK_SOFT_TIME_LIMIT_SECONDS: int = 5 * 60
    OCR_TASK_SOFT_TIME_LIMIT_SECONDS: int = 5 * 60
    TABLE_TASK_SOFT_TIME_LIMIT_SECONDS: int = 5 * 60

    # What bounds a task (#294): no task is killed for being big, only an operation that does not
    # come back is. A hung parse is killed after OCR_PARSE_TIMEOUT_SECONDS (the parser's own worker
    # process, so the task itself carries on and fails cleanly). Every task also has a soft limit as a
    # safety net - an exception raised in the task, never a kill - and the long ones their own below.
    OCR_PARSE_TIMEOUT_SECONDS: int = 60 * 60
    TASK_SOFT_TIME_LIMIT_SECONDS: int = 2 * 60 * 60
    # A ZIP import over this ends as failed, with a summary of what was created (never left running).
    IMPORT_SOFT_TIME_LIMIT_SECONDS: int = 2 * 60 * 60
    # An index rebuild is resumable, so it runs in slices: when one ends, the next task carries on
    # from what the database says is left. Over REBUILD_MAX_SLICES slices (24 h by default), it fails.
    REBUILD_SLICE_SECONDS: int = 3 * 60 * 60
    REBUILD_MAX_SLICES: int = 8
    # How long Redis waits for a task to be acknowledged before handing it to another worker (tasks
    # acknowledge when they end, `acks_late`). Above every limit here, or a long task would run twice
    # at once; it is also how long a task whose worker died waits to be run again.
    BROKER_VISIBILITY_TIMEOUT_SECONDS: int = 4 * 60 * 60
    # Fetching a URL: connecting to the site - short, a site down fails fast - then the whole download,
    # a file served by it included - long, a large PDF from a slow site takes a while.
    URL_FETCH_CONNECT_TIMEOUT_SECONDS: int = 30
    # A long document's chunking (911 pages: hundreds of LLM windows, thousands of chunks): how many
    # windows the "llm" strategy asks the model about at once, and how many chunks one embedding call
    # takes - one call per chunk, one after the other, would take hours.
    CHUNKING_LLM_CONCURRENCY: int = 8
    EMBED_BATCH_SIZE: int = 64
    # The pages of a file written (its screenshot stored, its text sent) this many at a time.
    PAGE_WRITE_CONCURRENCY: int = 8
    # A PDF of more than PARSE_RANGE_PAGES pages is extracted in ranges of that many pages, each by a task
    # of its own (parse_page_range), PARSE_WINDOW of them at a time: a range that ends starts the next, so
    # the queue never holds more than that of a document. Each range has its own OCR_PARSE_TIMEOUT_SECONDS.
    PARSE_RANGE_PAGES: int = 25
    PARSE_WINDOW: int = 4
    # The windows of pages of a document that the QA and the entity extraction are run on (one task each): this
    # many of each kind at a time per document, a window that ends sending the one that follows its lane. So
    # the queue never holds more than that of a document, and the documents take turns instead of one's
    # thousand windows making the next one wait.
    ENRICHMENT_WINDOW: int = 4
    # A file copied from another system (#457) has its text on one page, and the summary reads by pages: it is cut,
    # in memory only, into pages of this many words.
    SYNC_SUMMARY_WORDS_PER_PAGE: int = 500
    # The description of a collection copied from another system is made from a sample of its files (#457): this many,
    # of different names, the first DESCRIBE_SAMPLE_CHARS characters of each. A file with less than
    # DESCRIBE_MIN_CHARS characters of text says nothing of the collection and is passed over.
    DESCRIBE_SAMPLE_FILES: int = 5
    DESCRIBE_SAMPLE_CHARS: int = 3000
    DESCRIBE_MIN_CHARS: int = 500
    URL_FETCH_TIMEOUT_SECONDS: int = 30 * 60
    # RustFS/S3: connecting, and waiting for the next bytes of a transfer.
    STORAGE_CONNECT_TIMEOUT_SECONDS: int = 10
    STORAGE_READ_TIMEOUT_SECONDS: int = 60

    # ZIP import (#223): what an archive may expand to - unset, no limit. Over ZIP_IMPORT_MAX_FILES
    # files or ZIP_IMPORT_MAX_TOTAL_BYTES once decompressed, the whole archive is refused; a single
    # file over ZIP_IMPORT_MAX_FILE_BYTES, compressed more than ZIP_IMPORT_MAX_RATIO times, or more
    # than ZIP_IMPORT_MAX_DEPTH folders deep is skipped and listed in the summary. Only the ratio is set
    # by default: it is what stops a zip bomb, and a real file is never compressed that much.
    # A big ZIP is read in batches of IMPORT_BATCH_FILES files, each by a task of its own (import_zip_batch),
    # IMPORT_WINDOW of them at a time: a batch that ends starts the next (#334).
    IMPORT_BATCH_FILES: int = 50
    IMPORT_WINDOW: int = 4
    ZIP_IMPORT_MAX_FILES: int | None = None
    ZIP_IMPORT_MAX_TOTAL_BYTES: int | None = None
    ZIP_IMPORT_MAX_FILE_BYTES: int | None = None
    ZIP_IMPORT_MAX_RATIO: int | None = 100
    ZIP_IMPORT_MAX_DEPTH: int | None = None
    TESSDATA_PATH: str | None = None

    # A tabular file's text page (the CSV of a sheet, for being read: chunking skips it): this many rows of each sheet.
    # The rest is in the sheet's typed copy, which SQL reads.
    TABULAR_PAGE_MAX_ROWS: int = 10_000

    # The scheduled refresh of URL documents (#19): the minutes of each hour the beat (run inside each
    # worker, see the Dockerfile's `-B`) looks for documents due for one - on the hour and at half
    # past, the times a schedule can be set to. Several replicas each running their own beat is
    # harmless: the backend hands each due document to one scan only.
    URL_REFRESH_SCAN_MINUTES: str = "0,30"

    # The job that looks for collections with no description and asks for one (#457): every
    # this many minutes (0: none). A collection asked for is not asked for again before DESCRIBE_RETRY_HOURS, so one
    # with nothing to read, or that the model cannot describe, does not cost a call at every pass. Several replicas
    # each running their own beat is harmless for the same reason.
    DESCRIBE_SCAN_MINUTES: int = 60
    DESCRIBE_RETRY_HOURS: int = 24

    # Logging (#305): stdout - JSON for kubectl/Loki, or readable - from LOG_LEVEL up. The lines a task
    # logs from TASK_LOG_LEVEL up are also sent to the backend, to be followed in Muffin as it runs.
    LOG_FORMAT: Literal["console", "json"] = "console"
    LOG_LEVEL: str = "INFO"
    TASK_LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(case_sensitive=True, env_file=(".env", ".env.local"), extra="ignore")


settings = WorkerSettings()
