# 客服多 Agent 系统 Demo

这是一个基于 **Python + FastAPI** 的本地可运行客服多 Agent 系统示例项目，面向以下典型客服场景：

- 订单查询
- 物流查询
- 退款政策解释
- 退款申请判断
- 投诉升级
- 人工转接

系统通过多个 Agent 串联完成从意图识别、信息检索、决策生成、质检审核到必要时自动创建工单的完整流程。

## 项目成果

该项目构建了一个面向客服场景的多 Agent 系统，重点解决人工客服在订单查询、物流跟踪、退款政策解释和复杂工单分流中的效率瓶颈。系统将客服处理链路拆分为 Intent Agent、Retrieval Agent、Decision Agent 和 QA Agent 四个核心模块，通过统一编排实现“意图识别—信息检索—决策生成—质检校验—工单触发”的完整闭环。

在工程实现上，项目已完成模块化代码结构设计、服务层抽象、Mock 数据构建、接口封装与 README 文档说明，支持通过 FastAPI 对外提供统一调用入口。当前版本虽然使用 mock 订单、物流和知识库数据，但整体架构已具备平滑扩展到真实业务系统的能力，后续可直接接入真实订单中心、物流网关、企业知识库或 RAG 检索服务。

## 预期业务价值

- 重复性咨询自动解决率预计可达到 60%~80%
- 人工客服平均处理时长预计缩短 40%~70%
- 首响时间预计下降 50% 以上
- 在日均 300~1000 条会话规模下，月均预计节省 80~200 小时人工处理成本
- 提升客服答复一致性，降低跨系统查询和人工分流成本

## 可扩展方向

- 接入真实订单中心 API
- 接入真实物流轨迹查询接口
- 接入企业知识库 / RAG 检索能力
- 增加 LLM 驱动的复杂意图识别与多轮上下文理解
- 增加工单状态回写、人工接管和质检审计能力


## 1. 项目结构

```text
customer-service-multi-agent/
├─ app/
│  ├─ agents/
│  ├─ core/
│  ├─ data/
│  ├─ models/
│  ├─ services/
│  ├─ utils/
│  ├─ config.py
│  └─ main.py
├─ docs/
├─ .env.example
├─ README.md
└─ requirements.txt
```

## 2. 核心模块说明

- **Intent Agent**：识别用户问题意图，并提取订单号
- **Retrieval Agent**：从知识库、订单、物流等 mock 服务中拉取上下文
- **Decision Agent**：结合业务规则生成回复、动作、置信度和原因
- **QA Agent**：检查退款政策合规性、风险表达、人工复核需求和是否允许自动发送
- **Orchestrator**：负责串联整个流程，并按规则创建工单

## 3. 环境要求

- Python 3.10+
- pip

## 4. 安装依赖

在项目根目录执行：

```bash README.md
pip install -r requirements.txt
```

## 5. 启动服务

Windows PowerShell 或通用终端执行：

```bash README.md
uvicorn app.main:app --reload
```

服务默认地址：

- API: `http://127.0.0.1:8000`
- Swagger 文档: `http://127.0.0.1:8000/docs`

## 6. API 说明

### GET /health

健康检查接口。

示例返回：

```json README.md
{
  "status": "ok",
  "app_name": "Customer Service Multi-Agent Demo",
  "version": "0.1.0"
}
```

### POST /chat

请求体：

```json README.md
{
  "user_id": "CUST001",
  "message": "我的订单 ORD1001 现在是什么状态？"
}
```

返回体至少包含：

- `intent`
- `retrieved_context`
- `decision`
- `qa_result`
- `final_response`
- `ticket_result`

## 7. curl 测试示例

### 示例 1：订单查询

```bash README.md
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"CUST001","message":"请帮我查询订单 ORD1001 的状态"}'
```

### 示例 2：物流查询

```bash README.md
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"CUST002","message":"订单 ORD1002 物流到哪了？"}'
```

### 示例 3：退款政策咨询

```bash README.md
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"CUST003","message":"你们的退款政策是什么？7天无理由怎么申请？"}'
```

### 示例 4：投诉升级

```bash README.md
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"CUST004","message":"我要投诉，这个订单处理太慢了，订单号 ORD1003"}'
```

## 8. 本地开发建议

### 可选：复制环境变量模板

```bash README.md
copy .env.example .env
```

Linux/macOS 可使用：

```bash README.md
cp .env.example .env
```

## 9. 系统流程

完整流程如下：

1. 用户发送消息到 `/chat`
2. Intent Agent 识别意图并提取订单号
3. Retrieval Agent 查询知识库、订单和物流 mock 数据
4. Decision Agent 根据业务规则生成处理建议
5. QA Agent 进行政策和风险校验
6. Orchestrator 汇总结果并在需要时创建工单
7. 返回客服工作台可直接消费的结构化 JSON

## 10. 扩展方向

当前项目使用 mock 数据，后续可直接扩展为真实生产版本：

- 对接真实订单中心 API
- 对接真实物流网关
- 接入向量知识库 / RAG
- 接入 LLM 完善复杂意图识别
- 增加工单状态流转与客服工作台回写
