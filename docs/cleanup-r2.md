# Clean Up Cloudflare R2 Files

After uploading reels, video and thumbnail files remain in your R2 bucket. Since Instagram fetches them during processing and no longer needs them afterward, you can safely delete old files to save storage.

## Usage

Delete all files older than 24 hours (default):

```bash
python -m reeler.cleanup
```

## Options

### Custom age threshold

Delete files older than 48 hours:

```bash
python -m reeler.cleanup --max-age 48
```

Delete files older than 1 hour:

```bash
python -m reeler.cleanup --max-age 1
```

### Dry run (preview only)

See what would be deleted without actually deleting:

```bash
python -m reeler.cleanup --dry-run
```

Output:

```
Cleaning up files older than 24h under 'reeler/'...
  [DRY RUN] Would delete: reeler/videos/1770633202_my-video.mp4 (uploaded 2026-02-08 15:00:00)
  [DRY RUN] Would delete: reeler/thumbnails/1770633202_cover.jpg (uploaded 2026-02-08 15:00:00)

Would delete 2 file(s), kept 1 file(s).
```

### Filter by prefix

Only clean up videos (keep thumbnails):

```bash
python -m reeler.cleanup --prefix reeler/videos/
```

Only clean up thumbnails:

```bash
python -m reeler.cleanup --prefix reeler/thumbnails/
```

## Combining Options

Preview deletion of video files older than 12 hours:

```bash
python -m reeler.cleanup --max-age 12 --prefix reeler/videos/ --dry-run
```

## Automating Cleanup

To run cleanup automatically on a schedule, add a cron job (Linux/macOS) or Task Scheduler entry (Windows):

### Linux/macOS (cron)

```bash
# Run daily at midnight
0 0 * * * cd /path/to/Reeler && .venv/bin/python -m reeler.cleanup
```

### Windows (Task Scheduler)

1. Open Task Scheduler
2. Create a Basic Task
3. Set trigger to Daily
4. Action: Start a program
   - Program: `C:\path\to\Reeler\.venv\Scripts\python.exe`
   - Arguments: `-m reeler.cleanup`
   - Start in: `C:\path\to\Reeler`
