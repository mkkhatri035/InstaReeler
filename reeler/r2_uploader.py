import os
import time
import mimetypes
import boto3
from reeler.config import (
    R2_ACCESS_KEY_ID,
    R2_SECRET_ACCESS_KEY,
    R2_ENDPOINT_URL,
    R2_BUCKET_NAME,
    R2_PUBLIC_URL,
)


def _get_client():
    return boto3.client(
        "s3",
        endpoint_url=R2_ENDPOINT_URL,
        aws_access_key_id=R2_ACCESS_KEY_ID,
        aws_secret_access_key=R2_SECRET_ACCESS_KEY,
        region_name="auto",
    )


def upload_file(local_path: str, prefix: str = "reeler") -> str:
    """Upload a local file to Cloudflare R2 and return its public URL."""
    filename = os.path.basename(local_path)
    timestamp = int(time.time())
    key = f"{prefix}/{timestamp}_{filename}"

    content_type = mimetypes.guess_type(local_path)[0] or "application/octet-stream"

    client = _get_client()
    client.upload_file(
        local_path,
        R2_BUCKET_NAME,
        key,
        ExtraArgs={"ContentType": content_type},
    )

    public_url = f"{R2_PUBLIC_URL}/{key}"
    print(f"  Uploaded to R2: {public_url}")
    return public_url
