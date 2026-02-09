# Reeler

Upload Instagram Reels with custom thumbnails via the Instagram Graph API.

## Quick Start

```bash
# 1. Set up
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # fill in your credentials

# 2. Upload a reel
python -m reeler.cli --video my-reel.mp4 --thumbnail cover.jpg --caption "My reel!"

# 3. Clean up old R2 files
python -m reeler.cleanup
```

## Docs

| Guide | Description |
|-------|-------------|
| [Setup](docs/setup.md) | Quick setup guide — Python, credentials, .env config |
| [Instagram API Setup](docs/instagram-api-setup.md) | Step-by-step: create Meta app, get access token and user ID |
| [Cloudflare R2 Setup](docs/cloudflare-r2-setup.md) | Step-by-step: create bucket, enable public access, get API keys |
| [Upload a Reel](docs/upload-reel.md) | How to upload reels with/without thumbnails and captions |
| [Clean Up R2](docs/cleanup-r2.md) | Delete old video/thumbnail files from Cloudflare R2 |
| [CLI Reference](docs/cli-reference.md) | All commands, flags, and examples |
| [Video Requirements](docs/video-requirements.md) | Video and thumbnail format specs |

## Project Structure

```
Reeler/
├── reeler/
│   ├── cli.py           # Upload reels (--video, --thumbnail, --caption)
│   ├── cleanup.py       # Delete old files from R2 (--max-age, --dry-run)
│   ├── config.py        # Loads .env credentials
│   ├── r2_uploader.py   # Cloudflare R2 file upload
│   └── instagram.py     # Instagram Graph API client
├── docs/                # Documentation
├── .env.example         # Credential template
├── requirements.txt     # Python dependencies
└── README.md
```
