# 系统概览

## 1. 目标

本项目实现一个面向客服场景的多 Agent 系统 Demo，用于提升以下场景处理效率：

- 重复性的订单和物流查询
- 退款政策统一口径解释
- 退款申请的初步审核
- 投诉与复杂问题的自动升级分流

## 2. Agent 分工

### Intent Agent

负责：
- 识别意图类型
- 提取订单号
- 生成初步分类理由和置信度

支持意图：
- `order_query`
- `logistics_query`
- `refund_policy`
- `refund_request`
- `complaint`
- `human_handoff`
- `unknown`

### Retrieval Agent

负责聚合检索上下文：
- knowledge_base
- order_service
- logistics_service
- 政策与售后规则

### Decision Agent

负责输出：
- `reply`
- `action`
- `confidence`
- `reason`

### QA Agent

负责检查：
- 是否符合退款政策
- 是否包含风险表达
- 是否需要人工复核
- 是否允许自动发送

## 3. 服务层

系统内置 4 个 mock 服务：

- `knowledge_base`
- `order_service`
- `logistics_service`
- `ticket_service`

这些服务当前使用内存 mock 数据，但接口形式已具备扩展到真实外部系统的基础。

## 4. 编排流程

```text
用户输入
  -> Intent Agent
  -> Retrieval Agent
  -> Decision Agent
  -> QA Agent
  -> Orchestrator 汇总
  -> 必要时创建 Ticket
  -> 返回最终响应
```

## 5. 工单创建规则

满足以下情况之一时自动创建工单：

- 用户投诉
- 用户明确要求人工服务
- 退款需要人工复核
- QA 判断需要人工介入

## 6. 返回结构

`POST /chat` 返回统一 JSON，包含：

- `intent`
- `retrieved_context`
- `decision`
- `qa_result`
- `final_response`
- `ticket_result`

## 7. 后续可扩展点

- 接入数据库保存会话和工单历史
- 接入真实 CRM / ERP / WMS / TMS 接口
- 使用规则引擎或 LLM 提高意图识别能力
- 引入消息队列处理异步工单流转
- 增加客服质检评分与审计日志
