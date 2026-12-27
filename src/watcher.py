"""Run one stock check cycle."""
from __future__ import annotations

import logging
from datetime import datetime, timezone

from src.config import load_config
from src.inventory import StockStatus, check_product
from src.notifier import send_discord_dm
from src.state import load_state, save_state

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
LOG = logging.getLogger("stock-watcher")


def main() -> None:
    config = load_config()
    state = load_state()
    changed = False
    now = datetime.now(timezone.utc).isoformat()

    if not config["products"]:
        LOG.info("No products configured. Add entries to config/products.json.")
        return

    for product in config["products"]:
        result = check_product(product, config["pincode"])
        current = result.status.value
        previous = state.get(product["id"], {}).get("status", "UNKNOWN")

        LOG.info("%s: %s (%s)", product["name"], current, result.detail)

        # Only a confirmed OUT_OF_STOCK -> IN_STOCK transition triggers an alert.
        if previous == StockStatus.OUT_OF_STOCK.value and current == StockStatus.IN_STOCK.value:
            message = (
                f"🟢 Restock detected: {product['name']}\n"
                f"Pincode: {config['pincode']}\n"
                f"Detected: {now}\n"
                f"{product['url']}"
            )
            send_discord_dm(message)

        # Do not overwrite a known state with UNKNOWN.
        if current != StockStatus.UNKNOWN.value:
            state[product["id"]] = {"status": current, "checked_at": now}
            changed = True

    if changed:
        save_state(state)


if __name__ == "__main__":
    main()
