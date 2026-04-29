from __future__ import annotations

import re

from app.data.mock_data import AFTER_SALES_RULES, COMPLAINT_ESCALATION_RULES
from app.models.schemas import IntentResult


class IntentAgent:
    """Rule-based intent classifier for customer service requests."""

    ORDER_ID_PATTERN = re.compile(r"ORD\d{4,}", re.IGNORECASE)

    def classify(self, message: str) -> IntentResult:
        normalized = message.strip().lower()
        order_id = self._extract_order_id(message)

        if any(keyword in message for keyword in AFTER_SALES_RULES["human_handoff_keywords"]):
            return IntentResult(intent="human_handoff", confidence=0.96, reason="用户明确要求人工协助", extracted_order_id=order_id)

        if any(keyword in message for keyword in COMPLAINT_ESCALATION_RULES["keywords"]):
            return IntentResult(intent="complaint", confidence=0.95, reason="命中投诉升级关键词", extracted_order_id=order_id)

        if any(keyword in normalized for keyword in ["退款政策", "退货政策", "退款规则", "7天无理由", "能退吗"]):
            return IntentResult(intent="refund_policy", confidence=0.92, reason="用户咨询退款政策", extracted_order_id=order_id)

        if any(keyword in normalized for keyword in ["申请退款", "我要退款", "退货", "退款", "取消订单"]):
            return IntentResult(intent="refund_request", confidence=0.9, reason="用户提出退款/退货诉求", extracted_order_id=order_id)

        if any(keyword in normalized for keyword in ["物流", "快递", "配送", "到哪了", "签收", "运单"]):
            return IntentResult(intent="logistics_query", confidence=0.93, reason="用户查询物流信息", extracted_order_id=order_id)

        if order_id or any(keyword in normalized for keyword in ["订单", "订单状态", "查单", "购买记录"]):
            return IntentResult(intent="order_query", confidence=0.88, reason="用户查询订单信息", extracted_order_id=order_id)

        return IntentResult(intent="unknown", confidence=0.55, reason="未匹配到明确意图，建议澄清问题", extracted_order_id=order_id)

    def _extract_order_id(self, message: str) -> str | None:
        matched = self.ORDER_ID_PATTERN.search(message)
        return matched.group(0).upper() if matched else None
