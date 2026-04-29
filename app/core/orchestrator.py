from __future__ import annotations

from app.agents.decision_agent import DecisionAgent
from app.agents.intent_agent import IntentAgent
from app.agents.qa_agent import QAAgent
from app.agents.retrieval_agent import RetrievalAgent
from app.config import Settings
from app.models.schemas import ChatResponse, TicketResult
from app.services.ticket_service import TicketService
from app.utils.logger import setup_logger


class CustomerServiceOrchestrator:
    """Orchestrates the end-to-end customer service multi-agent workflow."""

    def __init__(
        self,
        settings: Settings,
        intent_agent: IntentAgent,
        retrieval_agent: RetrievalAgent,
        decision_agent: DecisionAgent,
        qa_agent: QAAgent,
        ticket_service: TicketService,
    ) -> None:
        self.settings = settings
        self.intent_agent = intent_agent
        self.retrieval_agent = retrieval_agent
        self.decision_agent = decision_agent
        self.qa_agent = qa_agent
        self.ticket_service = ticket_service
        self.logger = setup_logger(level=settings.log_level)

    def handle_chat(self, user_id: str, message: str) -> ChatResponse:
        self.logger.info("Received chat from user_id=%s", user_id)

        intent_result = self.intent_agent.classify(message)
        retrieved_context = self.retrieval_agent.retrieve(intent_result)
        decision = self.decision_agent.decide(message, intent_result, retrieved_context)
        qa_result = self.qa_agent.review(intent_result, decision, retrieved_context)
        ticket_result = self._handle_ticket_creation(
            user_id=user_id,
            message=message,
            intent=intent_result.intent,
            action=decision.action,
            retrieved_context=retrieved_context.model_dump(),
            qa_needs_human_review=qa_result.needs_human_review,
        )

        final_response = decision.reply
        if not qa_result.allow_auto_send:
            final_response = "当前回复需要进一步复核，已记录您的问题并将尽快处理。"

        return ChatResponse(
            intent=intent_result,
            retrieved_context=retrieved_context,
            decision=decision,
            qa_result=qa_result,
            final_response=final_response,
            ticket_result=ticket_result,
        )

    def _handle_ticket_creation(
        self,
        *,
        user_id: str,
        message: str,
        intent: str,
        action: str,
        retrieved_context: dict,
        qa_needs_human_review: bool,
    ) -> TicketResult:
        should_create = False
        priority = "medium"
        queue = "general"
        reason = "No ticket needed"

        if intent == "complaint" and self.settings.auto_create_ticket_on_complaint:
            should_create = True
            priority = "high"
            queue = "complaint"
            reason = "Complaint auto escalation"
        elif intent == "human_handoff" and self.settings.auto_create_ticket_on_handoff:
            should_create = True
            priority = "high"
            queue = "human_service"
            reason = "Human handoff requested"
        elif action == "manual_review_refund" or qa_needs_human_review:
            should_create = True
            priority = "medium"
            queue = "after_sales"
            reason = "Manual review required"

        if not should_create:
            return TicketResult(created=False, reason=reason)

        ticket = self.ticket_service.create_ticket(
            user_id=user_id,
            intent=intent,
            message=message,
            context=retrieved_context,
            priority=priority,
            queue=queue,
        )
        return TicketResult(
            created=ticket["created"],
            ticket_id=ticket["ticket_id"],
            priority=ticket["priority"],
            queue=ticket["queue"],
            reason=reason,
        )
