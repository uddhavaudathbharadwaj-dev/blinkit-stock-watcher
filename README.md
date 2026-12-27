# Blinkit Stock Watcher

A notification-only stock-change monitor scaffold for Bengaluru pincode **560068**. It never purchases products or places orders.

## Current status

The project currently includes a **mock inventory provider** so the workflow and notification pipeline can be tested safely. It does not yet read live Blinkit stock. Connect a live source only if Blinkit explicitly authorizes automated access or provides an official feed/API. Do not bypass bot protection, CAPTCHAs, login restrictions, or access controls.

## Features

- GitHub Actions schedule (every 15 minutes) and manual runs
- Product list in `config/products.json`
- State-change detection; unknown stock is never treated as out of stock
- Optional Discord bot DM notifications
- No checkout, purchasing, or order-placement code

## Setup

1. Edit `config/products.json` and add products you want to monitor. Keep in mind this file is public in this repository.
2. In Discord, create a bot using the Discord Developer Portal, add it to a server you share with the bot, and allow the bot to send you DMs.
3. Add these repository Actions secrets:
   - `DISCORD_BOT_TOKEN`: the bot token (never put it in a file)
   - `DISCORD_USER_ID`: your Discord user ID
4. Run the **Stock watcher** workflow manually from the Actions tab.

The first run records the observed state. Notifications are sent for later confirmed transitions from unavailable to available. The mock provider reports `UNKNOWN`, so it will not generate false restock alerts.

## Product configuration

Each entry has:
- `id`: stable unique identifier
- `name`: display name
- `url`: product page URL

Example:

```json
{
  "pincode": "560068",
  "products": [
    {
      "id": "sample-item",
      "name": "Sample item",
      "url": "https://blinkit.com/"
    }
  ]
}
```

## Schedule and limitations

The workflow is scheduled every 15 minutes. GitHub Actions schedules are best-effort and may start late. Notifications happen after a change is detected, not instantly. The live inventory adapter is intentionally not implemented until an authorized source is available.

The workflow commits its small stock-state file back to the public repository so state survives between temporary GitHub-hosted runs. Do not put personal or sensitive information in that file.
