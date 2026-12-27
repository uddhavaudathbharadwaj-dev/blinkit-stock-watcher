"""Inventory provider boundary.

The default provider deliberately returns UNKNOWN. Replace it only with a
source whose automated use is explicitly authorized.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any


class StockStatus(str, Enum):
    IN_STOCK = "IN_STOCK"
    OUT_OF_STOCK = "OUT_OF_STOCK"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class InventoryResult:
    status: StockStatus
    detail: str = ""


def check_product(product: dict[str, Any], pincode: str) -> InventoryResult:
    """Mock implementation: no network requests are made."""
    del product, pincode
    return InventoryResult(
        StockStatus.UNKNOWN,
        "Mock provider is active; no authorized live inventory source is configured.",
    )
