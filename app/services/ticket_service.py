from __future__ import annotations

from datetime import datetime
from typing import Any, Dict


class TicketService:
    """Mock ticket creation service."""

    def create_ticket(self, *, user_id: str, intent: str, message: str, context: Dict[str, Any], priority: str = "medium", queue: str = "general") -> Dict[str, Any]:
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        ticket_id = f"TK-{timestamp}-{user_id[-3:]}"
        return {
            "created": True,
            "ticket_id": ticket_id,
            "priority": priority,
            "queue": queue,
            "reason": f"Ticket created for intent={intent}",
            "payload": {
                "user_id": user_id,
                "message": message,
                "context": context,
            },
        }
