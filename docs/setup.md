# Setup Guide

## 1. Python Environment

Requires Python 3.10+.

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Instagram Credentials

### Create a Meta Developer App

1. Go to [developers.facebook.com](https://developers.facebook.com)
2. Click **My Apps** > **Create App**
3. Select **Business** type, name it (e.g., "Reeler")
4. Add the **Instagram Graph API** product
5. Keep the app in **Development Mode** (no App Review needed for personal use)

### Account Requirements

- Your Instagram account must be a **Business** or **Creator** account
- It must be linked to a **Facebook Page**

### Get an Access Token

1. Go to [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
2. Select your app, click **Generate Access Token**
3. Grant permissions: `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`
4. Copy the short-lived token

### Exchange for a Long-Lived Token (60 days)

Open this URL in your browser (replace the 3 values):

```
https://graph.facebook.com/v21.0/oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=YOUR_SHORT_LIVED_TOKEN
```

The JSON response contains your long-lived token.

### Get Your Instagram User ID

Using your long-lived token:

```
https://graph.instagram.com/v21.0/me?fields=id,username&access_token=YOUR_TOKEN
```

The `id` in the response is your `INSTAGRAM_USER_ID`.

### Token Types

| Token prefix | Auth flow | API host |
|---|---|---|
| `EAA...` | Facebook Login | `graph.facebook.com` |
| `IGA...` | Instagram Direct Login | `graph.instagram.com` |

Set `GRAPH_API_HOST` in your `.env` accordingly.

## 3. Cloudflare R2

### Create a Bucket

1. Log in to [Cloudflare Dashboard](https://dash.cloudflare.com)
2. Go to **R2 Object Storage** > **Create bucket**
3. Name it (e.g., `reeler`)
4. Under **Settings** > **Public access**, enable the R2.dev subdomain or add a custom domain

### Create API Credentials

1. Go to **R2 Object Storage** > **Manage R2 API Tokens**
2. Click **Create API Token**
3. Set permissions to **Object Read & Write**
4. Scope it to your bucket
5. Copy the **Access Key ID** and **Secret Access Key** (secret is shown only once)

### Find Your Account ID

Your Account ID is in the Cloudflare dashboard URL: `dash.cloudflare.com/<account-id>`, or shown on the R2 overview page.

## 4. Configure .env

Copy the example and fill in your values:

```bash
cp .env.example .env
```

```env
# Instagram Graph API
INSTAGRAM_ACCESS_TOKEN=your_token
INSTAGRAM_USER_ID=your_user_id
GRAPH_API_VERSION=v21.0
GRAPH_API_HOST=graph.instagram.com

# Cloudflare R2
R2_ACCOUNT_ID=your_account_id
R2_ACCESS_KEY_ID=your_key_id
R2_SECRET_ACCESS_KEY=your_secret_key
R2_BUCKET_NAME=reeler
R2_PUBLIC_URL=https://pub-xxx.r2.dev
```

## 5. Verify

Test that everything is configured correctly:

```bash
python -c "from reeler.config import *; print('Config loaded OK')"
```
