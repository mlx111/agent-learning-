# 项目路线图：生产级 Agent 与 RAG 系统

## 文档目标

这份文档用于指导你基于当前代码基础，逐步构建两个真正适合求职展示的项目：

1. **生产级 AI Agent 服务**
2. **生产级 RAG 系统**

它结合了你现有的本地代码基础，以及课程导图中新增的重点能力，包括：

- LangGraph 工作流
- 生产级 Agent API 服务
- PostgreSQL 持久化记忆
- Redis 缓存与故障恢复
- MCP 工具接入
- Function Calling
- HITL 人工审核
- Query Rewriter
- RAG 事实核验
- Sub Graph
- Ragas 评估
- PEFT / QLoRA 微调扩展能力

---

# 一、当前代码基础与可复用资产

你当前本地仓库中，最值得复用的目录和能力如下。

## 1. `longchain\Agent智能体`
适合作为 Agent 项目的基础目录。

### 可复用能力
- `agent\reActAgent.py`
  - 已经有基于 `create_agent` 的 Agent 调用逻辑
- `agent\tools\agent_tools.py`
  - 已经有工具定义
- `agent\tools\middleware.py`
  - 已经有工具监控、动态提示词切换、中间件思路
- `中间件.py`
  - 已有 middleware 入门示例
- `app.py`
  - 已有 Streamlit 交互界面基础

### 当前不足
- 还不是完整 LangGraph 工作流
- 缺少服务化 API
- 缺少持久化记忆方案
- 缺少异步任务和恢复机制
- 缺少生产级日志与评估

---

## 2. `longchain\RAG项目`
适合作为生产级 RAG 项目的基础目录。

### 可复用能力
- `knowledge_base.py`
  - 已有知识库入库和基础 metadata
- `vector_stroge.py`
  - 已有 Chroma 检索基础
- `rag.py`
  - 已有基础 RAG 问答链
- `history_file.py`
  - 已有历史会话基础
- `app_qa.py`
  - 可能可作为简单问答入口继续扩展

### 当前不足
- 还是基础版 RAG
- 缺少混合检索
- 缺少重排序
- 缺少 Query Rewrite
- 缺少事实核验
- 缺少评估体系
- 缺少 LangGraph 化 pipeline

---

## 3. `longchain\mcp`
适合作为 MCP 接入方向的起点。

### 可复用能力
- `db_server.py`
  - 已经有 MCP Server 的起步入口

### 当前不足
- 功能过少
- 缺少实际 tool / resource
- 缺少与 Agent 的完整联动
- 缺少异常处理、安全约束、服务说明

---

## 4. `longchain\Agent智能体\paper_writer_agent`
适合作为“复杂多阶段 Agent / 检索+生成工作流”的高级参考项目。

### 可复用能力
- 工程目录组织较清晰
- 有 `agents / core / retrieval / models / export / tests`
- 有 evidence-aware 的写作链路
- 有较好的作品化潜力

### 当前不足
- 与你主求职路线还未完全统一
- 可以作为高级作品，但不建议优先超过“生产级 Agent 服务”和“生产级 RAG 系统”

---

# 二、项目规划总览

建议你最终形成 **双主项目 + 一个加分项目** 的结构。

## 主项目 A：生产级 AI Agent 服务
目标是做一个像企业内部 AI 助手那样的系统，具备：

- 对外 API 服务
- LangGraph 工作流
- Tool Calling
- MCP 接入
- 多模型支持
- 会话记忆
- 人工审核
- 异步任务
- 可观测性
- 故障恢复

## 主项目 B：生产级 RAG 系统
目标是做一个真正能讲“检索优化、评估、事实核验”的项目，具备：

- 文档清洗
- 向量化
- 检索器
- Query Rewrite
- 过滤与重排序
- 事实核验
- LangGraph Pipeline
- 评估
- 匿名化处理

## 加分项目 C：微调 / 行业模型项目
目标不是优先完成，而是在前两个主项目基本成型之后，作为简历差异化补充：

- LoRA / QLoRA
- Qwen2.5 或其他本地模型
- 法律、医疗、情感等垂直场景
- 推理服务化

---

# 三、主项目 A：生产级 AI Agent 服务路线图

## 1. 项目目标

构建一个面向实际业务场景的 Agent 服务，支持：

- 对话输入
- 问题分类
- 工具调用
- 外部 MCP 工具接入
- 用户会话状态保存
- 人工审核节点
- 多模型切换
- API 返回 + 前端展示
- 错误恢复与任务追踪

建议最终项目名示例：

- `production-agent-service`
- `langgraph-agent-platform`
- `enterprise-agent-assistant`

---

## 2. 核心能力模块

### 模块 1：对外 API 服务
建议技术栈：
- `FastAPI`

目标能力：
- 提供 `/chat`
- 提供 `/task/{task_id}`
- 提供 `/session/{session_id}`
- 提供 `/health`
- 提供 `/admin/review`

---

### 模块 2：LangGraph 工作流
建议设计节点：

1. `classify`
2. `plan`
3. `tool_select`
4. `call_tools`
5. `review_needed`
6. `human_review`
7. `generate`
8. `finalize`

建议状态字段：
- `session_id`
- `user_query`
- `intent`
- `tool_calls`
- `tool_results`
- `review_required`
- `review_status`
- `messages`
- `final_answer`
- `trace_id`

---

### 模块 3：工具与 MCP 接入
目标能力：
- 支持本地 Python tool
- 支持 MCP server tool
- 支持统一的 tool registry
- 支持工具描述优化
- 支持工具白名单和权限控制

可接入工具示例：
- 天气查询
- 用户信息查询
- 数据库查询
- 本地文件检索
- FAQ 查询
- RAG 查询工具

---

### 模块 4：记忆系统
目标能力：
- short-term memory
- long-term memory
- session 恢复
- 会话续聊
- 历史裁剪

建议存储：
- `PostgreSQL`
- 或先用 SQLite 过渡，再升级 PostgreSQL

记忆层建议区分：
- `conversation history`
- `business memory`
- `user profile`
- `tool trace`

---

### 模块 5：HITL 人工审核
课程图里这一块非常重要，也是项目亮点。

建议审核场景：
- 高风险问题
- 关键工具调用前确认
- 生成报告前确认
- 敏感数据访问确认

审核能力建议：
- 待审核任务列表
- 审核通过 / 驳回
- 审核意见记录
- 重试与回滚

---

### 模块 6：多模型统一接入
目标能力：
- OpenAI 风格模型
- 通义 / Qwen
- Ollama 本地模型
- 模型路由切换

建议统一抽象：
- `ChatModelProvider`
- `EmbeddingProvider`

支持配置：
- 默认模型
- 回退模型
- 任务类型对应模型

---

### 模块 7：缓存与恢复
建议技术栈：
- `Redis`

目标能力：
- 工具结果缓存
- 热点问答缓存
- 异步任务状态缓存
- 客户端重试后状态恢复

---

### 模块 8：异步任务系统
课程图里提到 `task_id` 查询，这是非常典型的生产化需求。

建议能力：
- 提交长任务返回 `task_id`
- 客户端轮询任务状态
- 支持任务取消
- 支持失败重试
- 支持任务结果持久化

可选技术：
- 先用 FastAPI 后台任务
- 后续可升级 Celery + Redis

---

### 模块 9：前端与可视化
最小可行方案：
- Streamlit
- 或 Rich 命令行
- 或简单前后端分离页面

建议展示内容：
- 当前路由节点
- 当前 tool 调用
- 历史会话
- review 状态
- trace 信息

---

### 模块 10：日志与错误处理
必须具备：
- trace_id
- session_id
- 当前节点
- tool name
- tool args
- tool result status
- model provider
- latency
- error reason

---

## 3. 开发阶段拆分

### 阶段 A1：最小可运行版本
目标：
- FastAPI 接口
- LangGraph 最小工作流
- 1~2 个内置工具
- 基础对话功能

### 阶段 A2：增强工具体系
目标：
- MCP 接入
- 工具注册机制
- 工具失败处理
- 统一返回结构

### 阶段 A3：记忆与持久化
目标：
- session 恢复
- short-term memory 裁剪
- PostgreSQL 存储

### 阶段 A4：人工审核与异步任务
目标：
- review 流程
- task_id 查询
- 状态恢复

### 阶段 A5：生产化增强
目标：
- Redis 缓存
- 多模型路由
- tracing
- 部署文档
- README
- 架构图

---

## 4. 简历亮点表达建议

这个项目最终要能被表达成：

- 基于 `FastAPI + LangGraph` 构建生产级 Agent 服务
- 实现 `Tool Calling + MCP 工具接入 + HITL 审核`
- 支持 `PostgreSQL` 会话持久化与 `Redis` 缓存恢复
- 支持异步任务调度与 `task_id` 查询
- 提升系统稳定性、可追踪性与可扩展性

---

# 四、主项目 B：生产级 RAG 系统路线图

## 1. 项目目标

构建一个更接近企业级知识问答系统的 RAG 项目，而不是基础 demo。

建议最终项目名示例：

- `production-rag-system`
- `enterprise-rag-platform`
- `langgraph-rag-pipeline`

---

## 2. 核心能力模块

### 模块 1：数据清洗
目标能力：
- 去噪
- 去重
- 清理空白文本
- 文本规范化
- 异常字符处理

建议保留字段：
- `source`
- `title`
- `category`
- `create_time`
- `chunk_id`
- `doc_id`
- `permission_level`

---

### 模块 2：数据切分与向量化
目标能力：
- 多种 chunk 策略对比
- 不同 chunk_size 实验
- overlap 调优
- embedding 模型可切换

建议扩展：
- 基于文档结构分块
- 段落级 chunk
- 标题感知 chunk

---

### 模块 3：上下文检索器
目标能力：
- 向量检索
- metadata filter
- top-k 调优
- 多路召回
- 召回链路可观测

---

### 模块 4：无关信息过滤器
这是从课程图里新增的重点内容。

目标能力：
- 过滤低相关文档
- 降低上下文污染
- 控制 prompt 长度
- 过滤噪声 chunk

可以做的策略：
- 基于分数阈值
- 基于规则
- 基于二次判断模型
- 基于 reranker

---

### 模块 5：Query Rewriter
目标能力：
- 用户问题标准化
- 消歧
- 同义改写
- 意图增强
- 查询扩展

建议设计链路：
1. 原始问题
2. 改写问题
3. 多路查询候选
4. 检索

---

### 模块 6：CoT Reasoning
注意：不是为了炫技，而是为了更复杂问答的多阶段推理。

目标能力：
- 检索前问题拆解
- 检索后证据组织
- 回答前逻辑整理

---

### 模块 7：相关性检查与事实核验
这是生产级 RAG 的关键亮点。

目标能力：
- 回答是否由检索证据支持
- 引用是否相关
- 是否存在幻觉
- 是否需要拒答或降级回答

建议输出字段：
- `answer`
- `sources`
- `support_level`
- `fact_check_result`
- `needs_human_review`

---

### 模块 8：LangGraph RAG Pipeline
建议节点设计：

1. `sanitize_input`
2. `rewrite_query`
3. `retrieve`
4. `filter_docs`
5. `rerank`
6. `reason_over_context`
7. `fact_check`
8. `generate_answer`
9. `finalize`

---

### 模块 9：Sub Graph
课程图里专门提到这一点，适合做成亮点。

可以用在：
- 检索子图
- 事实核验子图
- 匿名化子图
- 多路问题拆解子图

---

### 模块 10：匿名化与去匿名化
如果你做法律、医疗、企业内部文档场景，这一块很有价值。

目标能力：
- 输入文本脱敏
- 实体占位
- 输出恢复
- 日志安全记录

---

### 模块 11：Ragas 评估
建议评估维度：
- answer relevance
- faithfulness
- context precision
- context recall

这是你面试时非常能加分的一点。

---

## 3. 开发阶段拆分

### 阶段 B1：基础 RAG 升级
目标：
- 在现有 `RAG项目` 基础上重构模块
- 增加 metadata
- 增加 top-k 配置
- 优化 prompt

### 阶段 B2：高级检索增强
目标：
- Query Rewrite
- 无关信息过滤
- rerank
- 多路召回

### 阶段 B3：LangGraph Pipeline
目标：
- 把 RAG 主链路改造成 LangGraph pipeline
- 加入 trace
- 加入路由图

### 阶段 B4：事实核验与匿名化
目标：
- 回答支持度判断
- 引用来源检查
- 敏感数据脱敏

### 阶段 B5：评估与包装
目标：
- 引入 Ragas
- 建立评估数据集
- 输出 README
- 输出架构图
- 输出实验报告

---

## 4. 简历亮点表达建议

这个项目最终要能被表达成：

- 基于 `LangChain + LangGraph` 构建生产级 RAG 系统
- 引入 `Query Rewrite + 无关信息过滤 + 事实核验 + Ragas 评估`
- 支持脱敏处理、检索优化与上下文治理
- 提升问答准确性、可解释性与可观测性

---

# 五、加分项目 C：微调 / 行业模型路线图

## 1. 适合什么时候做
只有在主项目 A 和 B 已经比较完整之后，再做这个加分项目。

## 2. 推荐目标
做一个轻量、可运行、可解释的微调项目，不要一开始就追求大而全。

## 3. 推荐方向
- 法律问答助手
- 医疗问答助手
- 情感陪聊助手
- 企业采购问答
- 心理问诊问答

## 4. 推荐技术点
- Qwen2.5 指令模型
- LoRA / QLoRA
- Unsloth
- 4bit / 8bit
- LLaMA Factory
- 模型导出与推理服务

## 5. 推荐表达方式
把它作为：
- “我理解 RAG 与微调差异”
- “我会做轻量场景微调”
- “我能把模型接到业务场景”

而不是把它作为唯一主项目。

---

# 六、建议的技术栈组合

## Agent 服务项目技术栈
- Python
- FastAPI
- LangChain
- LangGraph
- PostgreSQL
- Redis
- MCP
- Streamlit / Rich
- Pydantic
- Logging / Tracing

## RAG 项目技术栈
- Python
- LangChain
- LangGraph
- Chroma / Milvus
- Embedding 模型
- Ragas
- Prompt 模板
- Metadata Filter
- Rerank
- Query Rewrite

## 微调项目技术栈
- Transformers
- PEFT
- Unsloth
- QLoRA
- Qwen2.5
- LLaMA Factory
- 推理服务工具

---

# 七、推荐的代码目录规划

## 生产级 Agent 服务建议目录
```text
production_agent_service/
├─ app/
│  ├─ api/
│  ├─ schemas/
│  ├─ services/
│  ├─ agents/
│  ├─ tools/
│  ├─ memory/
│  ├─ storage/
│  ├─ config/
│  └─ main.py
├─ tests/
├─ docs/
├─ README.md
└─ requirements.txt
```

## 生产级 RAG 系统建议目录
```text
production_rag_system/
├─ app/
│  ├─ ingest/
│  ├─ clean/
│  ├─ chunk/
│  ├─ embed/
│  ├─ retrieve/
│  ├─ rerank/
│  ├─ rewrite/
│  ├─ verify/
│  ├─ graph/
│  ├─ eval/
│  ├─ api/
│  └─ main.py
├─ data/
├─ tests/
├─ docs/
├─ README.md
└─ requirements.txt
```

---

# 八、优先级与时间建议

## 第一优先级
先完成：
1. 生产级 RAG 系统
2. 生产级 Agent 服务

原因：
- 最贴合你现有代码基础
- 最贴合当前 AI 应用求职市场
- 最容易形成可讲的项目亮点

## 第二优先级
再补：
- MCP 深化
- PostgreSQL / Redis
- Ragas 评估
- LangGraph Sub Graph
- HITL

## 第三优先级
最后再补：
- LoRA / QLoRA
- 本地模型推理部署
- 垂直场景微调

---

# 九、面试时这份路线图要如何转化为价值

你最终不是要说：

“我学了很多概念。”

而是要说：

## 对 Agent 项目
- 我做了一个生产级 Agent 服务
- 它有完整 API
- 有 LangGraph 工作流
- 有工具接入和 MCP 集成
- 有记忆持久化、人工审核、异步任务和故障恢复

## 对 RAG 项目
- 我做了一个生产级 RAG 系统
- 不是简单向量检索
- 我做了 Query Rewrite、过滤、核验和评估
- 我能解释如何降低幻觉、如何做上下文治理

## 对微调项目
- 我知道什么时候用 RAG，什么时候用微调
- 我能做轻量 PEFT 微调
- 我能把模型适配到具体垂直场景

---

# 十、最终建议

对你当前阶段来说，最重要的不是平均学习所有方向，而是：

1. 先把基础代码升级成项目
2. 让项目具备生产化结构
3. 让项目具备评估与可观测性
4. 让项目能讲清楚设计权衡
5. 再用微调项目做加分

最推荐的执行顺序是：

**基础 RAG 重构 -> 生产级 RAG -> LangGraph Agent -> MCP 集成 -> FastAPI 服务化 -> PostgreSQL / Redis -> HITL / 异步任务 -> Ragas 评估 -> 微调加分项目**

如果你能把这条路线真正落地成 2 个主项目 + 1 个加分项目，你的求职竞争力会明显提升。
