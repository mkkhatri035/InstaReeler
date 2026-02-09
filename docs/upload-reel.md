# Upload a Reel

## Basic Upload

Upload a video as a Reel with a caption:

```bash
python -m reeler.cli --video path/to/video.mp4 --caption "Your caption here"
```

This will:
1. Upload the video to Cloudflare R2
2. Create an Instagram Reel container
3. Wait for processing to finish
4. Publish the Reel

The first frame of the video is used as the cover image.

## Upload with Custom Thumbnail

Provide a JPEG image to use as the Reel's cover:

```bash
python -m reeler.cli --video path/to/video.mp4 --thumbnail path/to/cover.jpg --caption "My reel"
```

The thumbnail is uploaded to R2 separately and passed to Instagram via the `cover_url` parameter.

## Upload without Caption

Caption is optional — just omit the `--caption` flag:

```bash
python -m reeler.cli --video path/to/video.mp4
```

## Caption Tips

- Maximum 2,200 characters
- Up to 30 hashtags
- Up to ~30 @mentions
- Line breaks are supported — wrap your caption in quotes:

```bash
python -m reeler.cli --video video.mp4 --caption "First line

Second line after a break

#hashtag #reels"
```

## What Happens Under the Hood

1. **R2 Upload** — Your video (and thumbnail if provided) are uploaded to your Cloudflare R2 bucket, generating public URLs.
2. **Container Creation** — A POST request is made to the Instagram Graph API with `media_type=REELS`, the video URL, and optional cover URL.
3. **Polling** — The API processes the video asynchronously. The script polls every 5 seconds until the status is `FINISHED` (up to 5 minutes).
4. **Publishing** — Once processed, a publish request makes the Reel live on your profile.
5. **Permalink** — The script fetches and displays the direct link to your published Reel.

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `Cannot parse access token` | Wrong API host for your token type | Set `GRAPH_API_HOST=graph.instagram.com` for IGA tokens |
| `400 Bad Request` on container | Video URL not publicly accessible | Check R2 bucket has public access enabled |
| Container stuck `IN_PROGRESS` | Video is large or Instagram is slow | Wait longer — the script polls for up to 5 minutes |
| `ERROR` status on container | Video format not supported | Ensure MP4/MOV with H.264, 3-90 seconds, max 1 GB |
