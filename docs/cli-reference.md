# CLI Reference

## reeler.cli — Upload Reels

```bash
python -m reeler.cli [OPTIONS]
```

### Options

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--video PATH` | Yes | — | Path to the video file (MP4/MOV) |
| `--thumbnail PATH` | No | — | Path to the cover image (JPEG). If omitted, the first frame is used |
| `--caption TEXT` | No | `""` | Reel caption (max 2,200 chars, 30 hashtags) |

### Examples

```bash
# Minimal — video only
python -m reeler.cli --video reel.mp4

# With caption
python -m reeler.cli --video reel.mp4 --caption "Check this out! #reels"

# With thumbnail and caption
python -m reeler.cli --video reel.mp4 --thumbnail cover.jpg --caption "My reel"

# Multi-line caption
python -m reeler.cli --video reel.mp4 --caption "Line one

Line two

#hashtag"
```

### Output

```
[1/3] Uploading video to Cloudflare R2...
  Uploaded to R2: https://pub-xxx.r2.dev/reeler/videos/1770633202_reel.mp4
[2/3] Uploading thumbnail to Cloudflare R2...
  Uploaded to R2: https://pub-xxx.r2.dev/reeler/thumbnails/1770633202_cover.jpg
[3/3] Publishing Reel to Instagram...
  Container created: 17940275280131419
  Container status: FINISHED
  Published! Media ID: 18073198580434519

Done! Reel published successfully.
  Media ID:  18073198580434519
  Permalink: https://www.instagram.com/reel/ABC123/
```

---

## reeler.cleanup — Clean Up R2 Files

```bash
python -m reeler.cleanup [OPTIONS]
```

### Options

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--max-age HOURS` | No | `24` | Delete files older than this many hours |
| `--prefix PREFIX` | No | `reeler/` | Only delete files under this prefix |
| `--dry-run` | No | — | Preview deletions without actually deleting |

### Examples

```bash
# Delete files older than 24 hours (default)
python -m reeler.cleanup

# Delete files older than 1 hour
python -m reeler.cleanup --max-age 1

# Preview only
python -m reeler.cleanup --dry-run

# Only clean videos, keep thumbnails
python -m reeler.cleanup --prefix reeler/videos/

# Combine: preview videos older than 12h
python -m reeler.cleanup --max-age 12 --prefix reeler/videos/ --dry-run
```
