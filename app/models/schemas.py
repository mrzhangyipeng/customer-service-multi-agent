from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


IntentType = Literal[
    "order_query",
    "logistics_query",
    "refund_policy",
    "refund_request",
    "complaint",
    "human_handoff",
    "unknown",
]


class ChatRequest(BaseModel):
    """Incoming chat request payload."""

    user_id: str = Field(..., description="Customer identifier")
    message: str = Field(..., min_length=1, description="Customer message")


class IntentResult(BaseModel):
    intent: IntentType
    confidence: float
    reason: str
    extracted_order_id: Optional[str] = None


class RetrievedContext(BaseModel):
    knowledge: Dict[str, Any] = Field(default_factory=dict)
    order: Dict[str, Any] = Field(default_factory=dict)
    logistics: Dict[str, Any] = Field(default_factory=dict)
    policies: Dict[str, Any] = Field(default_factory=dict)
    hints: List[str] = Field(default_factory=list)


class DecisionResult(BaseModel):
    reply: str
    action: str
    confidence: float
    reason: str


class QAResult(BaseModel):
    policy_compliant: bool
    has_risky_expression: bool
    needs_human_review: bool
    allow_auto_send: bool
    reason: str
    flagged_phrases: List[str] = Field(default_factory=list)


class TicketResult(BaseModel):
    created: bool
    ticket_id: Optional[str] = None
    priority: Optional[str] = None
    queue: Optional[str] = None
    reason: Optional[str] = None


class ChatResponse(BaseModel):
    intent: IntentResult
    retrieved_context: RetrievedContext
    decision: DecisionResult
    qa_result: QAResult
    final_response: str
    ticket_result: TicketResult


class HealthResponse(BaseModel):
    status: str
    app_name: str
    version: str
