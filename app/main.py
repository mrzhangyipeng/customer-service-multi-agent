from __future__ import annotations

from fastapi import FastAPI

from app.agents.decision_agent import DecisionAgent
from app.agents.intent_agent import IntentAgent
from app.agents.qa_agent import QAAgent
from app.agents.retrieval_agent import RetrievalAgent
from app.config import get_settings
from app.core.orchestrator import CustomerServiceOrchestrator
from app.models.schemas import ChatRequest, ChatResponse, HealthResponse
from app.services.knowledge_base import KnowledgeBaseService
from app.services.logistics_service import LogisticsService
from app.services.order_service import OrderService
from app.services.ticket_service import TicketService

settings = get_settings()
app = FastAPI(title=settings.app_name, version=settings.app_version)

knowledge_base_service = KnowledgeBaseService()
order_service = OrderService()
logistics_service = LogisticsService()
ticket_service = TicketService()

intent_agent = IntentAgent()
retrieval_agent = RetrievalAgent(knowledge_base_service, order_service, logistics_service)
decision_agent = DecisionAgent()
qa_agent = QAAgent()
orchestrator = CustomerServiceOrchestrator(
    settings=settings,
    intent_agent=intent_agent,
    retrieval_agent=retrieval_agent,
    decision_agent=decision_agent,
    qa_agent=qa_agent,
    ticket_service=ticket_service,
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", app_name=settings.app_name, version=settings.app_version)


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return orchestrator.handle_chat(user_id=request.user_id, message=request.message)
