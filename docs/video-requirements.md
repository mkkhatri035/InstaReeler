# Video & Thumbnail Requirements

## Video Specifications

| Spec | Requirement |
|------|-------------|
| Format | MP4 or MOV |
| Codec | H.264 or H.265 (HEVC) |
| Audio | AAC, 48 kHz max, mono or stereo |
| Resolution | 1080x1920 recommended (9:16 portrait) |
| Max width | 1920 px |
| Aspect ratio | 0.01:1 to 10:1 (9:16 recommended) |
| Frame rate | 23-60 FPS |
| Bitrate | VBR, max 5-6 Mbps |
| Duration | 3-90 seconds via API |
| File size | Up to 1 GB |
| Scan type | Progressive (no interlacing) |
| Moov atom | Must be at front of file |

### Duration Notes

- The API officially supports 3-90 seconds
- Some accounts may be capped at 60 seconds via API even if the Instagram app allows longer
- Test with your specific account if you need > 60 seconds

### Fixing Moov Atom

If your video has the moov atom at the end (common with some encoders), fix it with ffmpeg:

```bash
ffmpeg -i input.mp4 -c copy -movflags +faststart output.mp4
```

## Thumbnail / Cover Image

| Spec | Requirement |
|------|-------------|
| Format | JPEG (recommended) |
| Resolution | 1080x1920 (9:16) |
| Max file size | 8 MB |
| Color space | sRGB |

### Thumbnail Tips

- Design at 1080x1920 to match Reel dimensions exactly
- Keep important content centered — Instagram crops to square in the profile grid
- The URL must be publicly accessible with no redirects or signed URLs
