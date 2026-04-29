from __future__ import annotations

from app.data.mock_data import AFTER_SALES_RULES, COMPLAINT_ESCALATION_RULES
from app.models.schemas import IntentResult, RetrievedContext
from app.services.knowledge_base import KnowledgeBaseService
from app.services.logistics_service import LogisticsService
from app.services.order_service import OrderService


class RetrievalAgent:
    """Aggregate context from mock knowledge and business services."""

    def __init__(self, knowledge_base: KnowledgeBaseService, order_service: OrderService, logistics_service: LogisticsService) -> None:
        self.knowledge_base = knowledge_base
        self.order_service = order_service
        self.logistics_service = logistics_service

    def retrieve(self, intent_result: IntentResult) -> RetrievedContext:
        order = self.order_service.get_order(intent_result.extracted_order_id)
        logistics = self.logistics_service.get_logistics(intent_result.extracted_order_id)
        knowledge = self.knowledge_base.search_by_intent(intent_result.intent)
        policies = {
            "refund_policy": self.knowledge_base.get_refund_policy(),
            "after_sales_rules": AFTER_SALES_RULES,
            "complaint_rules": COMPLAINT_ESCALATION_RULES,
        }

        hints: list[str] = []
        if intent_result.extracted_order_id and not order:
            hints.append("订单号已识别，但未查询到订单记录")
        if intent_result.intent in {"order_query", "logistics_query", "refund_request"} and not intent_result.extracted_order_id:
            hints.append("建议引导用户提供订单号以便继续处理")
        if intent_result.intent == "complaint":
            hints.append("投诉类问题建议自动升级并保留完整上下文")

        return RetrievedContext(
            knowledge=knowledge,
            order=order,
            logistics=logistics,
            policies=policies,
            hints=hints,
        )
