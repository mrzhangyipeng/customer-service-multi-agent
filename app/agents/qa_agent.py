from __future__ import annotations

from app.models.schemas import DecisionResult, IntentResult, QAResult, RetrievedContext


class QAAgent:
    """Validate response against policy, risk language, and human review rules."""

    def review(self, intent_result: IntentResult, decision: DecisionResult, context: RetrievedContext) -> QAResult:
        refund_policy = context.policies.get("refund_policy", {})
        risk_phrases = refund_policy.get("risk_phrases", [])
        flagged = [phrase for phrase in risk_phrases if phrase in decision.reply]
        has_risky_expression = bool(flagged)

        policy_compliant = True
        reasons: list[str] = []

        if intent_result.intent == "refund_request":
            order = context.order
            if decision.action == "submit_refund_request" and order and not order.get("within_refund_window"):
                policy_compliant = False
                reasons.append("超出退款窗口却直接给出可退款结论")
            if not order:
                reasons.append("退款申请缺少订单核验，已建议补充订单号")

        needs_human_review = False
        if intent_result.intent in {"complaint", "human_handoff"}:
            needs_human_review = True
            reasons.append("投诉或人工诉求需人工复核")
        if decision.action in {"manual_review_refund", "create_priority_ticket", "create_handoff_ticket"}:
            needs_human_review = True
        if has_risky_expression:
            needs_human_review = True
            policy_compliant = False
            reasons.append("命中风险表达")

        allow_auto_send = policy_compliant and not has_risky_expression
        if needs_human_review and intent_result.intent in {"complaint", "human_handoff"}:
            allow_auto_send = True

        if not reasons:
            reasons.append("回复符合当前规则，可正常发送")

        return QAResult(
            policy_compliant=policy_compliant,
            has_risky_expression=has_risky_expression,
            needs_human_review=needs_human_review,
            allow_auto_send=allow_auto_send,
            reason="；".join(reasons),
            flagged_phrases=flagged,
        )
