from __future__ import annotations

from app.models.schemas import DecisionResult, IntentResult, RetrievedContext


class DecisionAgent:
    """Generate business response and suggested action from retrieved context."""

    def decide(self, message: str, intent_result: IntentResult, context: RetrievedContext) -> DecisionResult:
        intent = intent_result.intent

        if intent == "order_query":
            if context.order:
                order = context.order
                reply = (
                    f"订单 {order['order_id']} 当前状态为 {order['status']}，"
                    f"商品：{', '.join(order['items'])}，支付状态：{order['payment_status']}，"
                    f"退款状态：{order['refund_status']}。"
                )
                return DecisionResult(reply=reply, action="respond_with_order_status", confidence=0.94, reason="已成功查询到订单信息")
            return DecisionResult(reply="我暂未查询到对应订单，请您提供正确的订单号，例如 ORD1001。", action="ask_for_order_id", confidence=0.72, reason="缺少订单号或订单不存在")

        if intent == "logistics_query":
            if context.logistics:
                logistics = context.logistics
                latest_event = logistics.get("events", ["暂无物流节点"])[-1]
                reply = (
                    f"订单 {logistics['order_id']} 的物流承运商为 {logistics['carrier']}，"
                    f"当前状态：{logistics['status']}，最新进度：{latest_event}。"
                )
                return DecisionResult(reply=reply, action="respond_with_logistics_status", confidence=0.95, reason="已成功查询物流信息")
            return DecisionResult(reply="为了帮您查询物流，请提供订单号或运单关联订单号。", action="ask_for_order_id", confidence=0.75, reason="缺少物流查询所需订单信息")

        if intent == "refund_policy":
            policy = context.policies.get("refund_policy", {})
            rules = policy.get("rules", [])
            summary = policy.get("summary", "当前暂无退款政策说明。")
            reply = summary + (f" 关键规则包括：{'；'.join(rules[:3])}。" if rules else "")
            return DecisionResult(reply=reply, action="respond_with_policy", confidence=0.93, reason="基于知识库返回退款政策说明")

        if intent == "refund_request":
            if not context.order:
                return DecisionResult(reply="可以协助您处理退款申请，请先提供订单号以便核验订单状态。", action="ask_for_order_id", confidence=0.76, reason="退款申请必须先核验订单")

            order = context.order
            if order.get("refund_status") == "requested":
                return DecisionResult(reply=f"订单 {order['order_id']} 已存在退款申请，请耐心等待售后审核结果。", action="inform_existing_refund", confidence=0.9, reason="检测到重复退款申请")

            if order.get("within_refund_window"):
                return DecisionResult(reply=f"订单 {order['order_id']} 当前符合退款窗口要求，我可以为您提交退款申请并进入售后审核。", action="submit_refund_request", confidence=0.91, reason="订单处于可退款时间范围内")

            return DecisionResult(reply=f"订单 {order['order_id']} 目前可能已超出无理由退款时效，建议转人工复核是否满足特殊售后条件。", action="manual_review_refund", confidence=0.85, reason="订单可能超出标准退款窗口")

        if intent == "complaint":
            return DecisionResult(reply="非常抱歉给您带来不便，我将立即为您升级处理，并安排专员尽快跟进。", action="create_priority_ticket", confidence=0.96, reason="投诉类问题按规则升级高优先级工单")

        if intent == "human_handoff":
            return DecisionResult(reply="好的，已为您转接人工客服处理，请稍候。", action="create_handoff_ticket", confidence=0.97, reason="用户明确要求人工服务")

        return DecisionResult(reply="为了更准确帮助您，请补充订单号、物流问题或退款诉求等具体信息。", action="clarify_request", confidence=0.6, reason="问题信息不足，需要进一步澄清")
