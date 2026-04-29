"""Centralized mock data for demo services and agents."""

MOCK_ORDERS = {
    "ORD1001": {
        "order_id": "ORD1001",
        "customer_id": "CUST001",
        "status": "delivered",
        "created_at": "2024-05-01 10:15:00",
        "delivered_at": "2024-05-04 18:20:00",
        "items": ["无线耳机"],
        "amount": 399.0,
        "payment_status": "paid",
        "refund_status": "none",
        "within_refund_window": True,
    },
    "ORD1002": {
        "order_id": "ORD1002",
        "customer_id": "CUST002",
        "status": "shipped",
        "created_at": "2024-05-03 09:00:00",
        "delivered_at": None,
        "items": ["机械键盘"],
        "amount": 599.0,
        "payment_status": "paid",
        "refund_status": "none",
        "within_refund_window": False,
    },
    "ORD1003": {
        "order_id": "ORD1003",
        "customer_id": "CUST003",
        "status": "processing",
        "created_at": "2024-05-05 12:30:00",
        "delivered_at": None,
        "items": ["显示器支架"],
        "amount": 199.0,
        "payment_status": "paid",
        "refund_status": "requested",
        "within_refund_window": True,
    },
}

MOCK_LOGISTICS = {
    "ORD1001": {
        "order_id": "ORD1001",
        "carrier": "顺丰",
        "tracking_no": "SF123456789CN",
        "status": "已签收",
        "last_update": "2024-05-04 18:20:00",
        "events": [
            "2024-05-02 08:00:00 已揽收",
            "2024-05-03 14:30:00 运输中",
            "2024-05-04 18:20:00 已签收",
        ],
    },
    "ORD1002": {
        "order_id": "ORD1002",
        "carrier": "中通",
        "tracking_no": "ZT987654321CN",
        "status": "运输中",
        "last_update": "2024-05-04 16:00:00",
        "events": [
            "2024-05-03 13:00:00 已揽收",
            "2024-05-04 09:20:00 到达转运中心",
            "2024-05-04 16:00:00 运输中",
        ],
    },
    "ORD1003": {
        "order_id": "ORD1003",
        "carrier": "圆通",
        "tracking_no": "YT888888888CN",
        "status": "待出库",
        "last_update": "2024-05-05 13:10:00",
        "events": [
            "2024-05-05 13:10:00 仓库处理中",
        ],
    },
}

REFUND_POLICY = {
    "title": "7天无理由退款政策",
    "summary": "已签收商品在不影响二次销售的前提下，支持7天无理由退款。定制类商品、虚拟商品和已明确说明不支持无理由退货的商品除外。",
    "rules": [
        "退款申请需在签收后7天内发起。",
        "商品需保持完好，不影响二次销售。",
        "若商品存在质量问题，可优先走售后质检流程。",
        "订单已发货但未签收时，可尝试拦截，结果以仓配状态为准。",
    ],
    "risk_phrases": [
        "保证退款",
        "100%赔偿",
        "立刻到账",
        "无条件秒退",
    ],
}

AFTER_SALES_RULES = {
    "refund_request": {
        "eligible_statuses": ["delivered", "processing", "shipped"],
        "manual_review_conditions": [
            "order_not_found",
            "duplicate_refund_request",
            "out_of_window",
            "high_value_order",
        ],
    },
    "human_handoff_keywords": ["人工", "转人工", "客服", "专员", "电话回访"],
}

COMPLAINT_ESCALATION_RULES = {
    "keywords": ["投诉", "差评", "举报", "维权", "媒体", "12315"],
    "auto_escalate": True,
    "priority": "high",
    "sla": "2小时内人工跟进",
}

KNOWLEDGE_BASE = {
    "refund_policy": {
        "policy_id": "KB-REFUND-001",
        "content": REFUND_POLICY["summary"],
        "details": REFUND_POLICY["rules"],
    },
    "complaint_process": {
        "policy_id": "KB-COMPLAINT-001",
        "content": "如用户表达强烈不满、投诉监管或媒体曝光风险，应优先升级人工处理并保留沟通记录。",
        "details": [
            "确认用户诉求与订单信息。",
            "避免承诺超出政策范围的赔付。",
            "升级高优先级工单。",
        ],
    },
    "order_query": {
        "policy_id": "KB-ORDER-001",
        "content": "查询订单需优先核对订单号，再返回订单状态、金额和售后状态。",
        "details": [
            "订单号缺失时引导用户提供。",
            "涉及隐私信息时仅返回必要字段。",
        ],
    },
}
