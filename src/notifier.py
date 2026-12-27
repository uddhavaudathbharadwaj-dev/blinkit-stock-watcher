"""Send notifications through a Discord bot DM using the REST API."""
from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_BASE = "https://discord.com/api/v10"


def send_discord_dm(message: str) -> bool:
    token = os.environ.get("DISCORD_BOT_TOKEN")
    user_id = os.environ.get("DISCORD_USER_ID")
    if not token or not user_id:
        print("Discord secrets are not configured; skipping notification.")
        return False

    headers = {
        "Authorization": f"Bot {token}",
        "Content-Type": "application/json",
        "User-Agent": "BlinkitStockWatcher/1.0",
    }

    try:
        channel_request = Request(
            f"{API_BASE}/users/@me/channels",
            data=json.dumps({"recipient_id": user_id}).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        with urlopen(channel_request, timeout=20) as response:
            channel = json.loads(response.read().decode("utf-8"))

        message_request = Request(
            f"{API_BASE}/channels/{channel['id']}/messages",
            data=json.dumps({"content": message[:1900]}).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        with urlopen(message_request, timeout=20) as response:
            response.read()
        return True
    except (HTTPError, URLError, TimeoutError, KeyError, ValueError) as exc:
        print(f"Discord notification failed: {exc}")
        return False
