# Instagram Graph API Setup

Step-by-step guide to get your Instagram access token and user ID for publishing Reels.

## Prerequisites

- An Instagram account switched to **Business** or **Creator** (not Personal)
- A **Facebook Page** linked to your Instagram account

### Switch to Business/Creator Account

1. Open the Instagram app
2. Go to **Settings** > **Account type and tools** > **Switch to professional account**
3. Choose **Creator** or **Business**
4. Follow the prompts

### Link to a Facebook Page

1. In the Instagram app, go to **Settings** > **Account Center** > **Linked accounts** > **Facebook**
2. Link your Instagram account to a Facebook Page you manage
3. If you don't have a Page, create one at [facebook.com/pages/create](https://www.facebook.com/pages/create)

## Step 1: Create a Meta Developer App

1. Go to [developers.facebook.com](https://developers.facebook.com)
2. Log in with your Facebook account
3. Click **My Apps** (top right) > **Create App**
4. Select app type: **Business**
5. Enter an app name (e.g., "Reeler") and your contact email
6. Click **Create App**

Once created, you'll land on the App Dashboard. Note your:
- **App ID** — shown at the top of the dashboard
- **App Secret** — go to **App settings** > **Basic** > click **Show** next to App Secret

## Step 2: Add Instagram Graph API Product

1. In your App Dashboard, scroll down to **Add a Product**
2. Find **Instagram Graph API** and click **Set Up**
3. This enables the Instagram API endpoints for your app

**Important:** Keep the app in **Development Mode** (shown at the top of the dashboard). You do NOT need to publish the app or go through App Review for personal use. Development Mode gives you full access as the app admin.

## Step 3: Generate an Access Token

### Option A: Graph API Explorer (Recommended for Quick Setup)

1. Go to [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
2. In the top-right dropdown, select your app (e.g., "Reeler")
3. Click **Generate Access Token**
4. A login popup appears — grant these permissions:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_show_list`
   - `pages_read_engagement`
5. Click **Continue** and **OK** on any prompts
6. Copy the token shown in the Access Token field

This is a **short-lived token** (valid ~1-2 hours). You need to exchange it for a long-lived one.

### Option B: Instagram Direct Login

If you used Instagram Direct Login (available since July 2024), your token will start with `IGA` instead of `EAA`. Both work — just set the correct `GRAPH_API_HOST` in your `.env`:

| Token prefix | GRAPH_API_HOST |
|---|---|
| `EAA...` | `graph.facebook.com` |
| `IGA...` | `graph.instagram.com` |

## Step 4: Exchange for a Long-Lived Token

Short-lived tokens expire in ~1-2 hours. Exchange yours for a **long-lived token** (valid 60 days).

Open this URL in your browser, replacing the three placeholder values:

```
https://graph.facebook.com/v21.0/oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=YOUR_SHORT_LIVED_TOKEN
```

Where:
- `YOUR_APP_ID` — from Step 1
- `YOUR_APP_SECRET` — from Step 1
- `YOUR_SHORT_LIVED_TOKEN` — from Step 3

The response will be JSON:

```json
{
  "access_token": "EAABw...very_long_token_string...",
  "token_type": "bearer",
  "expires_in": 5184000
}
```

The `access_token` value is your **long-lived token**. This is your `INSTAGRAM_ACCESS_TOKEN`.

**Note:** `expires_in` is in seconds. 5184000 seconds = 60 days. You'll need to repeat this process when it expires.

## Step 5: Get Your Instagram User ID

Using your long-lived token, open this URL in your browser:

### For IGA tokens (Instagram Direct Login):

```
https://graph.instagram.com/v21.0/me?fields=id,username&access_token=YOUR_LONG_LIVED_TOKEN
```

### For EAA tokens (Facebook Login):

First, get your Facebook Pages:

```
https://graph.facebook.com/v21.0/me/accounts?access_token=YOUR_LONG_LIVED_TOKEN
```

This returns a list of Pages. Copy the `id` of the Page linked to your Instagram account. Then:

```
https://graph.facebook.com/v21.0/PAGE_ID?fields=instagram_business_account&access_token=YOUR_LONG_LIVED_TOKEN
```

The response:

```json
{
  "instagram_business_account": {
    "id": "17841463942559075"
  },
  "id": "123456789"
}
```

The `instagram_business_account.id` is your `INSTAGRAM_USER_ID`.

## Step 6: Configure .env

Add your values to the `.env` file:

```env
INSTAGRAM_ACCESS_TOKEN=your_long_lived_token_here
INSTAGRAM_USER_ID=your_numeric_user_id
GRAPH_API_VERSION=v21.0
GRAPH_API_HOST=graph.instagram.com
```

## Step 7: Verify

Test that your token works:

```bash
python -c "
from reeler.config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_USER_ID, GRAPH_API_BASE
import requests
r = requests.get(f'{GRAPH_API_BASE}/me', params={'fields': 'id,username', 'access_token': INSTAGRAM_ACCESS_TOKEN})
print(r.json())
"
```

You should see your Instagram user ID and username.

## Token Refresh

Long-lived tokens expire after 60 days. To refresh before expiry:

1. You can exchange a valid long-lived token for a new one after 24 hours:

```
https://graph.facebook.com/v21.0/oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=YOUR_CURRENT_LONG_LIVED_TOKEN
```

2. Update the `INSTAGRAM_ACCESS_TOKEN` in your `.env` with the new token

**Tip:** Set a calendar reminder for ~55 days to refresh your token before it expires.

## Required Permissions

| Permission | Purpose |
|---|---|
| `instagram_basic` | Read profile info and media |
| `instagram_content_publish` | Publish Reels, photos, and videos |
| `pages_show_list` | List Facebook Pages you manage |
| `pages_read_engagement` | Read Page data (required for Instagram API access) |

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `Invalid OAuth access token - Cannot parse access token` | Wrong `GRAPH_API_HOST` for your token type | Use `graph.instagram.com` for IGA tokens, `graph.facebook.com` for EAA tokens |
| `(#10) This endpoint requires the 'instagram_content_publish' permission` | Permission not granted | Re-generate your token and grant all 4 permissions |
| `(#100) You must be an admin of the page` | Page not linked to your Instagram | Link your Instagram to a Facebook Page in Instagram settings |
| `Application does not have permission for this action` | App not in Development Mode or user not admin | Check app mode in Meta Developer dashboard; ensure you're an admin |
| Token expired | 60-day token expired | Re-generate following Steps 3-4 |
