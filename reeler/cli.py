import argparse
import sys
from reeler.r2_uploader import upload_file
from reeler.instagram import upload_reel, get_media_permalink


def main():
    parser = argparse.ArgumentParser(
        description="Upload an Instagram Reel with a custom thumbnail."
    )
    parser.add_argument("--video", required=True, help="Path to the video file (MP4)")
    parser.add_argument("--thumbnail", help="Path to the thumbnail image (JPEG)")
    parser.add_argument("--caption", default="", help="Reel caption text")
    args = parser.parse_args()

    print("[1/3] Uploading video to Cloudflare R2...")
    video_url = upload_file(args.video, prefix="reeler/videos")

    cover_url = None
    if args.thumbnail:
        print("[2/3] Uploading thumbnail to Cloudflare R2...")
        cover_url = upload_file(args.thumbnail, prefix="reeler/thumbnails")
    else:
        print("[2/3] No thumbnail provided, using first frame.")

    print("[3/3] Publishing Reel to Instagram...")
    media_id = upload_reel(
        video_url=video_url,
        caption=args.caption,
        cover_url=cover_url,
    )

    permalink = get_media_permalink(media_id)
    print(f"\nDone! Reel published successfully.")
    print(f"  Media ID:  {media_id}")
    if permalink:
        print(f"  Permalink: {permalink}")


if __name__ == "__main__":
    main()
