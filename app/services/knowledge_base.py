from __future__ import annotations

from typing import Any, Dict, Optional

from app.data.mock_data import KNOWLEDGE_BASE, REFUND_POLICY


class KnowledgeBaseService:
    """Mock knowledge base service."""

    def search(self, topic: str) -> Dict[str, Any]:
        return KNOWLEDGE_BASE.get(topic, {})

    def get_refund_policy(self) -> Dict[str, Any]:
        return REFUND_POLICY

    def search_by_intent(self, intent: str) -> Dict[str, Any]:
        topic_mapping = {
            "refund_policy": "refund_policy",
            "refund_request": "refund_policy",
            "complaint": "complaint_process",
            "order_query": "order_query",
        }
        topic: Optional[str] = topic_mapping.get(intent)
        return KNOWLEDGE_BASE.get(topic, {}) if topic else {}
