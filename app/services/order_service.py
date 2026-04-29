from __future__ import annotations

from typing import Any, Dict, Optional

from app.data.mock_data import MOCK_ORDERS


class OrderService:
    """Mock order lookup service."""

    def get_order(self, order_id: Optional[str]) -> Dict[str, Any]:
        if not order_id:
            return {}
        return MOCK_ORDERS.get(order_id.upper(), {})
