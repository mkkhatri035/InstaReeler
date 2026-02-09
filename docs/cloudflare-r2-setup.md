# Cloudflare R2 Setup

Step-by-step guide to set up Cloudflare R2 for hosting video and thumbnail files.

## 1. Create a Cloudflare Account

1. Go to [cloudflare.com](https://www.cloudflare.com) and sign up (free tier works)
2. Verify your email address
3. Once logged in, note your **Account ID** — it's in the dashboard URL: `dash.cloudflare.com/<account-id>`, or shown on the right side of the R2 overview page

## 2. Create an R2 Bucket

1. In the Cloudflare dashboard sidebar, click **R2 Object Storage**
2. Click **Create bucket**
3. Enter a name (e.g., `reeler`)
4. Select a location hint closest to you (or leave as automatic)
5. Click **Create bucket**

Your `R2_BUCKET_NAME` is the name you chose (e.g., `reeler`).

## 3. Enable Public Access

Instagram's servers need to fetch your video and thumbnail files via public URLs. You must enable public access on the bucket.

### Option A: R2.dev Subdomain (Quick)

1. Go to your bucket > **Settings** tab
2. Scroll to **Public access**
3. Click **Allow Access** under the R2.dev subdomain section
4. Confirm by typing "allow"
5. Your public URL will be something like: `https://pub-abc123.r2.dev`

### Option B: Custom Domain (Better)

1. You need a domain managed by Cloudflare (added via the dashboard)
2. Go to your bucket > **Settings** > **Public access**
3. Click **Connect Domain**
4. Enter your subdomain (e.g., `cdn.yourdomain.com`)
5. Cloudflare auto-configures the DNS record
6. Your public URL will be: `https://cdn.yourdomain.com`

Use whichever URL you get as your `R2_PUBLIC_URL`.

## 4. Create API Credentials

You need an API token so the Reeler script can upload files to your bucket.

1. Go to **R2 Object Storage** in the sidebar
2. Click **Manage R2 API Tokens** (top right corner of the R2 overview page)
3. Click **Create API Token**
4. Configure the token:
   - **Token name**: Give it a name (e.g., "Reeler Upload")
   - **Permissions**: Select **Object Read & Write**
   - **Specify bucket(s)**: Select **Apply to specific buckets only** and choose your bucket (e.g., `reeler`)
   - **TTL**: Leave as default (no expiration) or set an expiry if preferred
5. Click **Create API Token**
6. You'll see two values:
   - **Access Key ID** — this is your `R2_ACCESS_KEY_ID`
   - **Secret Access Key** — this is your `R2_SECRET_ACCESS_KEY`

**Important:** Copy the Secret Access Key immediately. It is only shown once. If you lose it, you'll need to create a new token.

## 5. Find Your Account ID

If you haven't noted it already:

1. Go to the Cloudflare dashboard
2. Look at the URL: `dash.cloudflare.com/<account-id>`
3. Or go to **R2 Object Storage** — the Account ID is shown on the right side

This is your `R2_ACCOUNT_ID`.

## 6. Summary of Values

After completing the steps above, you should have these values for your `.env`:

```env
R2_ACCOUNT_ID=your_32_char_hex_account_id
R2_ACCESS_KEY_ID=your_32_char_hex_access_key
R2_SECRET_ACCESS_KEY=your_64_char_hex_secret_key
R2_BUCKET_NAME=reeler
R2_PUBLIC_URL=https://pub-xxx.r2.dev
```

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `403 Forbidden` on upload | API token doesn't have write permission | Recreate the token with **Object Read & Write** |
| Instagram can't fetch the video URL | Bucket isn't publicly accessible | Enable R2.dev subdomain or custom domain in bucket settings |
| `NoSuchBucket` error | Bucket name in `.env` doesn't match | Double-check `R2_BUCKET_NAME` matches exactly |
| `SignatureDoesNotMatch` | Wrong secret key or account ID | Verify `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, and `R2_ACCOUNT_ID` |

## Cost

Cloudflare R2 free tier includes:
- **10 GB** storage
- **10 million** Class A operations (writes) per month
- **1 million** Class B operations (reads) per month
- **No egress fees** (unlike AWS S3)

For uploading reels, you'll barely touch these limits.
