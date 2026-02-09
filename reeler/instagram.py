import time
import requests
from reeler.config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_USER_ID, GRAPH_API_BASE

POLL_INTERVAL = 5  # seconds
POLL_TIMEOUT = 300  # 5 minutes max


def create_reel_container(
    video_url: str,
    caption: str = "",
    cover_url: str | None = None,
    thumb_offset: int | None = None,
    share_to_feed: bool = True,
) -> str:
    """Create a Reel media container and return the container ID."""
    params = {
        "media_type": "REELS",
        "video_url": video_url,
        "caption": caption,
        "share_to_feed": str(share_to_feed).lower(),
        "access_token": INSTAGRAM_ACCESS_TOKEN,
    }
    if cover_url:
        params["cover_url"] = cover_url
    elif thumb_offset is not None:
        params["thumb_offset"] = str(thumb_offset)

    url = f"{GRAPH_API_BASE}/{INSTAGRAM_USER_ID}/media"
    resp = requests.post(url, data=params, timeout=30)
    if not resp.ok:
        print(f"  Error: {resp.status_code} — {resp.text}")
        resp.raise_for_status()
    container_id = resp.json()["id"]
    print(f"  Container created: {container_id}")
    return container_id


def poll_container_status(container_id: str) -> str:
    """Poll until the container is FINISHED or ERROR. Returns the final status."""
    url = f"{GRAPH_API_BASE}/{container_id}"
    params = {"fields": "status_code", "access_token": INSTAGRAM_ACCESS_TOKEN}
    elapsed = 0

    while elapsed < POLL_TIMEOUT:
        resp = requests.get(url, params=params, timeout=30)
        resp.raise_for_status()
        status = resp.json()["status_code"]
        print(f"  Container status: {status}")

        if status == "FINISHED":
            return status
        if status == "ERROR":
            raise RuntimeError(f"Container {container_id} processing failed.")

        time.sleep(POLL_INTERVAL)
        elapsed += POLL_INTERVAL

    raise TimeoutError(
        f"Container {container_id} did not finish within {POLL_TIMEOUT}s."
    )


def publish_reel(container_id: str) -> str:
    """Publish a finished container and return the media ID."""
    url = f"{GRAPH_API_BASE}/{INSTAGRAM_USER_ID}/media_publish"
    params = {
        "creation_id": container_id,
        "access_token": INSTAGRAM_ACCESS_TOKEN,
    }
    resp = requests.post(url, data=params, timeout=30)
    resp.raise_for_status()
    media_id = resp.json()["id"]
    print(f"  Published! Media ID: {media_id}")
    return media_id


def get_media_permalink(media_id: str) -> str | None:
    """Fetch the permalink for a published media item."""
    url = f"{GRAPH_API_BASE}/{media_id}"
    params = {"fields": "permalink", "access_token": INSTAGRAM_ACCESS_TOKEN}
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json().get("permalink")


def upload_reel(
    video_url: str,
    caption: str = "",
    cover_url: str | None = None,
    thumb_offset: int | None = None,
    share_to_feed: bool = True,
) -> str:
    """Full flow: create container → poll → publish. Returns media ID."""
    container_id = create_reel_container(
        video_url=video_url,
        caption=caption,
        cover_url=cover_url,
        thumb_offset=thumb_offset,
        share_to_feed=share_to_feed,
    )
    poll_container_status(container_id)
    media_id = publish_reel(container_id)
    return media_id
