# CLAUDE.md

## Project Overview

Reeler is a Python CLI tool that uploads Instagram Reels with custom thumbnails. It uses the Instagram Graph API for publishing and Cloudflare R2 for temporary file hosting (Instagram requires publicly accessible URLs, not direct uploads).

## Architecture

Simple CLI — no web framework, no database. Three core modules + one utility:

- `reeler/cli.py` — CLI entrypoint (argparse). Orchestrates: upload to R2 → publish to Instagram
- `reeler/instagram.py` — Instagram Graph API client. Three-step flow: create container → poll status → publish
- `reeler/r2_uploader.py` — Uploads files to Cloudflare R2 via boto3 (S3-compatible), returns public URLs
- `reeler/cleanup.py` — Deletes old files from R2 bucket by age threshold
- `reeler/config.py` — Loads all credentials from `.env` using python-dotenv. Resolves `.env` relative to project root via `__file__`

## Key Technical Details

### Instagram API

- Uses `graph.instagram.com` (not `graph.facebook.com`) — required for Instagram Direct Login tokens (`IGA` prefix)
- Facebook Login tokens (`EAA` prefix) use `graph.facebook.com` — configurable via `GRAPH_API_HOST` env var
- Reel upload is async: create container → poll every 5s until `FINISHED` → publish
- Video and thumbnail must be publicly accessible URLs (no direct file upload to Instagram)
- Containers expire after 24 hours if not published

### Cloudflare R2

- S3-compatible API via boto3 with `region_name="auto"`
- Endpoint: `https://{account_id}.r2.cloudflarestorage.com`
- Files are keyed as `{prefix}/{timestamp}_{filename}` for uniqueness
- Public access via R2.dev subdomain or custom domain

### Rate Limits

- 25 published posts per 24h per Instagram account
- 200 API requests per hour per Instagram user
- Long-lived tokens expire in 60 days

## Running Commands

All commands must run from the project root with the venv activated, or use PYTHONPATH:

```bash
# Upload a reel
python -m reeler.cli --video video.mp4 --thumbnail cover.jpg --caption "text"

# Clean up old R2 files
python -m reeler.cleanup --max-age 24 --dry-run
```

## Credentials

All secrets live in `.env` (git-ignored). Never commit this file. Template is in `.env.example`.

Required env vars:
- `INSTAGRAM_ACCESS_TOKEN` — long-lived token (IGA or EAA prefix)
- `INSTAGRAM_USER_ID` — numeric Instagram user ID
- `GRAPH_API_HOST` — `graph.instagram.com` for IGA tokens, `graph.facebook.com` for EAA
- `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET_NAME`, `R2_PUBLIC_URL`

## Dependencies

Only three: `requests`, `boto3`, `python-dotenv`. No build system, no extras.

## Common Pitfalls

- Token type mismatch: IGA tokens fail on `graph.facebook.com` and vice versa
- R2 public access must be enabled or Instagram can't fetch the video/thumbnail URLs
- Signed/redirect URLs don't work for `cover_url` — must be direct, non-signed
- Video moov atom must be at the front of the file (use `ffmpeg -movflags +faststart` to fix)
- The `.env` is loaded relative to `config.py`'s parent directory, not cwd
