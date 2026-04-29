from __future__ import annotations

from typing import Any, Dict, Optional

from app.data.mock_data import MOCK_LOGISTICS


class LogisticsService:
    """Mock logistics tracking service."""

    def get_logistics(self, order_id: Optional[str]) -> Dict[str, Any]:
        if not order_id:
            return {}
        return MOCK_LOGISTICS.get(order_id.upper(), {})
