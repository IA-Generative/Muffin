import io

import boto3
from botocore.config import Config
from PIL import Image

from app.config import settings

# Enough for the header of a PNG or a JPEG: a page's size is read without downloading the page.
_HEAD_BYTES = 64 * 1024


class RustFsStorage:
    """What this worker needs of RustFS (S3-compatible): the size of a page's image."""

    def __init__(self) -> None:
        self._client = boto3.client(
            "s3",
            endpoint_url=settings.AWS_ENDPOINT_URL,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            config=Config(
                connect_timeout=settings.STORAGE_CONNECT_TIMEOUT_SECONDS,
                read_timeout=settings.STORAGE_READ_TIMEOUT_SECONDS,
                retries={"max_attempts": 3, "mode": "standard"},
            ),
        )

    def _get(self, key: str, byte_range: str | None = None) -> bytes:
        extra = {"Range": byte_range} if byte_range else {}
        return self._client.get_object(Bucket=settings.AWS_BUCKET, Key=key, **extra)["Body"].read()

    def image_size(self, key: str) -> tuple[int, int]:
        """(width, height) in pixels. The head of the file tells it; the whole file is read when it does not."""
        try:
            with Image.open(io.BytesIO(self._get(key, f"bytes=0-{_HEAD_BYTES - 1}"))) as image:
                return image.size
        except Exception:
            with Image.open(io.BytesIO(self._get(key))) as image:
                return image.size


storage = RustFsStorage()
