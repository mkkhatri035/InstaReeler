import argparse
from datetime import datetime, timezone, timedelta
from reeler.r2_uploader import _get_client
from reeler.config import R2_BUCKET_NAME


def cleanup(max_age_hours: int = 24, prefix: str = "reeler/", dry_run: bool = False):
    """Delete objects older than max_age_hours from the R2 bucket."""
    client = _get_client()
    cutoff = datetime.now(timezone.utc) - timedelta(hours=max_age_hours)
    deleted = 0
    skipped = 0

    paginator = client.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=R2_BUCKET_NAME, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            last_modified = obj["LastModified"]

            if last_modified < cutoff:
                if dry_run:
                    print(f"  [DRY RUN] Would delete: {key} (uploaded {last_modified})")
                else:
                    client.delete_object(Bucket=R2_BUCKET_NAME, Key=key)
                    print(f"  Deleted: {key} (uploaded {last_modified})")
                deleted += 1
            else:
                skipped += 1

    action = "Would delete" if dry_run else "Deleted"
    print(f"\n{action} {deleted} file(s), kept {skipped} file(s).")


def main():
    parser = argparse.ArgumentParser(
        description="Clean up old files from Cloudflare R2."
    )
    parser.add_argument(
        "--max-age",
        type=int,
        default=24,
        help="Delete files older than this many hours (default: 24)",
    )
    parser.add_argument(
        "--prefix",
        default="reeler/",
        help="Only delete files under this prefix (default: reeler/)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be deleted without actually deleting",
    )
    args = parser.parse_args()

    print(f"Cleaning up files older than {args.max_age}h under '{args.prefix}'...")
    cleanup(max_age_hours=args.max_age, prefix=args.prefix, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
