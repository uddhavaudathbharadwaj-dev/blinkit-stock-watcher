"""Load and validate the public product configuration."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "products.json"


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        config = json.load(handle)

    pincode = str(config.get("pincode", "")).strip()
    if not pincode.isdigit() or len(pincode) != 6:
        raise ValueError("config/products.json must contain a valid 6-digit pincode")

    products = config.get("products")
    if not isinstance(products, list):
        raise ValueError("'products' must be a list")

    seen: set[str] = set()
    for product in products:
        if not isinstance(product, dict):
            raise ValueError("Each product must be a JSON object")
        for field in ("id", "name", "url"):
            if not str(product.get(field, "")).strip():
                raise ValueError(f"Each product needs a non-empty '{field}'")
        product_id = str(product["id"]).strip()
        if product_id in seen:
            raise ValueError(f"Duplicate product id: {product_id}")
        seen.add(product_id)

    return {"pincode": pincode, "products": products}
