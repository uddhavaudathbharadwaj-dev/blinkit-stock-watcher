"""Pure helpers for deciding whether a stock change deserves an alert."""

from src.inventory import StockStatus


def should_notify_restock(previous: str, current: str) -> bool:
    """Alert only on a confirmed OUT_OF_STOCK -> IN_STOCK transition."""
    return (
        previous == StockStatus.OUT_OF_STOCK.value
        and current == StockStatus.IN_STOCK.value
    )
