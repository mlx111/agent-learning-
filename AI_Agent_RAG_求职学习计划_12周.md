# AI Agent / RAG / MCP 求职学习计划（12周每日版）

## 文档说明

这份计划面向以下求职方向：

- AI 应用开发工程师
- 大模型应用开发工程师
- RAG 工程师
- Agent 开发工程师
- 智能体开发工程师
- LLM 应用工程师

这份计划结合了两部分内容：

1. 你的目标学习方向  
   包括课程导图中的重点模块：`Prompt Engineering`、`RAG`、`Agentic RAG`、`Graph RAG`、`MCP`、`LangChain`、`LangGraph`、`Agent Skills`、`可观测性`、`智能体系统工程化`

2. 你当前本地已有代码基础  
   主要来自以下目录：
   - `longchain\langchain开发`
   - `longchain\RAG项目`
   - `longchain\Agent智能体`
   - `longchain\mcp`
   - `longchain\Agent智能体\paper_writer_agent`

---

# 一、你的当前基础评估

## 1. 已有基础

从现有代码来看，你已经具备以下能力：

### LangChain 基础
你已经接触并编写过：

- Prompt 模板
- Few-shot
- 输出解析器
- 基础链式调用
- 会话历史
- 向量检索
- RAG 问答
- Tool Calling
- Middleware
- Streamlit UI

### 已有代码基础对应

#### Prompt / Chain
- `longchain\langchain开发\chain的基础使用.py`
- `longchain\langchain开发\fewshot提示词模板.py`
- `longchain\langchain开发\通用提示词模板.py`
- `longchain\langchain开发\json解析器.py`
- `longchain\langchain开发\字符串输出解析器.py`

#### RAG
- `longchain\RAG项目\rag.py`
- `longchain\RAG项目\knowledge_base.py`
- `longchain\RAG项目\vector_stroge.py`
- `longchain\langchain开发\向量检索.py`
- `longchain\langchain开发\向量存储.py`

#### Memory / History
- `longchain\langchain开发\长期会话记录.py`
- `longchain\langchain开发\临时会话记忆.py`
- `longchain\RAG项目\history_file.py`

#### Agent
- `longchain\Agent智能体\agent\reActAgent.py`
- `longchain\Agent智能体\agent\tools\agent_tools.py`
- `longchain\Agent智能体\agent\tools\middleware.py`
- `longchain\Agent智能体\中间件.py`

#### UI / 应用
- `longchain\Agent智能体\app.py`
- `longchain\Agent智能体\paper_writer_agent\app.py`

#### MCP 起步
- `longchain\mcp\db_server.py`

---

## 2. 当前短板

你现在的状态更像：

- 会做 demo
- 会做学习型项目
- 有比较好的方向感
- 但还没有完全达到“求职级工程项目”的强度

### 当前最需要补的点

#### 高级 RAG
你还需要系统补齐：

- chunking 策略
- metadata 设计
- hybrid retrieval
- reranker
- query rewrite
- multi-query
- 检索评估
- RAG observability

#### LangGraph
你已经有 LangChain Agent 基础，但还需要：

- state
- node
- edge
- conditional routing
- checkpoint
- interrupt
- human-in-the-loop

#### MCP
目前你接触到了方向，但还没形成实战能力：

- MCP server
- MCP client
- stdio / HTTP 模式
- sampling
- agent 集成 MCP

#### 工程化
你还需要增强：

- 项目结构
- 日志
- 异常处理
- structured output
- schema 设计
- 测试
- 评估
- README
- 部署

---

# 二、学习总目标

12 周之后，你需要具备以下能力：

## 目标 1：能独立做一个高级 RAG 项目
至少具备：

- 文档导入
- 切分
- 向量化
- 检索
- 重排序
- 回答生成
- 来源展示
- 历史会话
- 基础评估

## 目标 2：能独立做一个 Agent 工作流项目
至少具备：

- tool calling
- 路由判断
- 状态管理
- 中间件
- 结构化输出
- 错误处理
- 可追踪调用链

## 目标 3：能做一个 MCP 集成项目
至少具备：

- MCP server
- MCP client
- 工具暴露
- 资源读取
- Agent 集成

## 目标 4：能把项目讲给面试官听
至少能清楚表达：

- 为什么这样设计
- 优化了什么
- 遇到过什么问题
- 如何评估效果
- 后续如何扩展

---

# 三、主学习路线

建议你的主线固定为：

**Python + LangChain + RAG + LangGraph + MCP + Streamlit/FastAPI + Observability + Evaluation + Deployment**

优先级建议如下：

## 第一优先级
- Prompt
- LangChain
- RAG
- Agent
- LangGraph
- MCP

## 第二优先级
- 评估
- 可观测性
- 工程化
- Milvus / LlamaIndex

## 第三优先级
- GraphRAG
- 多 Agent
- Agent Skills
- Agentic RL
- 低代码平台

---

# 四、执行规则

## 每天建议投入时间
- 最低：2 小时
- 理想：3~4 小时

## 每天固定学习模板
1. 看资料 30~45 分钟
2. 写代码 60~120 分钟
3. 写笔记 20~30 分钟
4. 做总结 10~15 分钟

## 每天固定记录模板
每天都写下面 4 句：

- 今天学了什么
- 它解决什么问题
- 我在项目里怎么用了
- 我还有什么没搞懂

## 每周固定动作
每周必须完成这 4 件事：

1. 写一份周总结
2. 提交至少 3 次代码
3. 做一次 3 分钟项目表达训练
4. 归档本周学习资料

---

# 五、12 周每日学习计划

---

# 第 1 周：整理基础，建立统一认知

## 本周目标
把已有代码梳理清楚，形成自己的 AI 技术地图。

## Day 1：梳理现有代码地图
### 学习内容
- 回顾 LangChain 基本构成
- model、prompt、parser、retriever、tool、agent 的关系

### 实操任务
梳理这些目录下的文件作用：

- `longchain\langchain开发`
- `longchain\RAG项目`
- `longchain\Agent智能体`

### 输出物
写一页文档：  
《我当前代码仓库的 AI 技术地图》

---

## Day 2：建立统一项目结构认知
### 学习内容
- Python 项目结构
- `.env`
- `requirements.txt`
- config 和业务逻辑分离

### 实操任务
设计未来项目统一结构：

- `app`
- `models`
- `prompts`
- `retrieval`
- `agents`
- `config`
- `tests`

### 输出物
一页目录结构草图

---

## Day 3：Prompt 体系回顾
### 学习内容
- system prompt
- user prompt
- context prompt
- few-shot prompt

### 实操任务
复盘这些文件：

- `longchain\langchain开发\fewshot提示词模板.py`
- `longchain\langchain开发\通用提示词模板.py`

### 输出物
《Prompt 模板设计规范 v1》

---

## Day 4：输出解析与结构化输出
### 学习内容
- 纯文本输出的问题
- JSON / schema 输出的价值

### 实操任务
复盘：

- `longchain\langchain开发\json解析器.py`
- `longchain\langchain开发\字符串输出解析器.py`

### 输出物
最小结构化输出 demo

---

## Day 5：记忆与历史会话
### 学习内容
- session
- history
- 短期记忆与长期会话

### 实操任务
复盘：

- `longchain\langchain开发\长期会话记录.py`
- `longchain\langchain开发\临时会话记忆.py`
- `longchain\RAG项目\history_file.py`

### 输出物
《短期记忆、长期会话记录、业务状态的区别》

---

## Day 6：日志与调试基础
### 学习内容
- 日志的价值
- 调试点设计

### 实操任务
复盘：

- `longchain\Agent智能体\agent\tools\middleware.py`

列出日志点：

- 用户输入
- prompt
- 检索数量
- 工具调用
- 模型响应
- 错误

### 输出物
日志字段清单

---

## Day 7：复盘日
### 任务
- 整理本周笔记
- 补跑没成功的示例
- 录一段 3 分钟语音，讲清你现有代码的技术结构

### 输出物
《第 1 周学习总结》

---

# 第 2 周：做出基础版 RAG 项目 v1

## 本周目标
把现有 `RAG项目` 整理成一个可讲清楚的知识库问答项目。

## Day 8：RAG 标准流程理解
### 学习内容
- ingest
- chunk
- embed
- store
- retrieve
- generate

### 实操任务
复盘：

- `longchain\RAG项目\knowledge_base.py`
- `longchain\RAG项目\vector_stroge.py`
- `longchain\RAG项目\rag.py`

### 输出物
RAG 流程图

---

## Day 9：Chunking 基础
### 学习内容
- chunk_size
- overlap
- 为什么切分影响检索效果

### 实操任务
做 2~3 组 chunk 参数实验

### 输出物
chunk 参数对比记录

---

## Day 10：Embedding 基础
### 学习内容
- embedding 的作用
- 相似度的意义
- 向量召回的局限

### 实操任务
整理你项目里 embedding 出现的位置和作用

### 输出物
《Embedding 在我的 RAG 项目里承担什么角色》

---

## Day 11：Retriever 与 top-k
### 学习内容
- retriever
- top-k
- 召回率与噪音之间的平衡

### 实操任务
让当前项目的 `top-k` 可配置，并做实验

### 输出物
top-k 对比记录表

---

## Day 12：RAG Prompt 设计
### 学习内容
- 参考资料如何注入 prompt
- 如何减少幻觉

### 实操任务
优化 `longchain\RAG项目\rag.py` 的 prompt

### 输出物
RAG Prompt v1

---

## Day 13：做成最小可运行项目
### 学习内容
- UI 层和业务层分离

### 实操任务
给 RAG 项目补一个最小可运行入口

### 输出物
基础版 `RAG v1`

---

## Day 14：复盘日
### 任务
你要用自己的话回答：

- 我的 RAG 流程是什么
- chunk 为什么这样选
- top-k 为什么这样设
- 检索结果如何影响生成

### 输出物
《第 2 周学习总结》

---

# 第 3 周：高级 RAG 第一部分

## 本周目标
从“会做基础 RAG”走向“会优化 RAG”。

## Day 15：识别基础 RAG 的问题
### 学习内容
- 召回不准
- 召回不全
- 上下文冗余
- 幻觉

### 实操任务
列出你当前 RAG 的 5 个问题

### 输出物
《我当前 RAG 项目的 5 个短板》

---

## Day 16：Metadata 设计
### 学习内容
- metadata filter 的作用
- source、time、category 等字段设计

### 实操任务
增强 `longchain\RAG项目\knowledge_base.py` 的 metadata 设计

### 输出物
metadata 设计表

---

## Day 17：Query Rewrite
### 学习内容
- 为什么用户提问不一定适合直接检索
- query rewrite 的价值

### 实操任务
做一个简单 query rewrite 层

### 输出物
query rewrite demo

---

## Day 18：Multi-query 思路
### 学习内容
- 多路召回思想
- 一个问题多种检索表达

### 实操任务
对一个问题手动设计 3 个变体，并测试召回差异

### 输出物
多路查询召回对比表

---

## Day 19：混合检索
### 学习内容
- 关键词检索
- 向量检索
- hybrid retrieval

### 实操任务
先设计方案，不急着写复杂实现

### 输出物
混合检索设计文档 v1

---

## Day 20：重排序 Rerank
### 学习内容
- 初召回和精排的区别
- 为什么 Rerank 能提高上下文质量

### 实操任务
在架构里预留 `rerank` 插槽

### 输出物
RAG v2 架构图

---

## Day 21：复盘日
### 任务
- 用 5 分钟讲一遍高级 RAG
- 整理本周笔记

### 输出物
《第 3 周学习总结》

---

# 第 4 周：高级 RAG 第二部分 + 项目升级

## 本周目标
做出一个可以写进简历的 `高级 RAG v2`

## Day 22：chunk 和 top-k 联合调优
### 学习内容
- chunk 和 top-k 之间的配合关系

### 实操任务
做参数实验

### 输出物
参数实验表

---

## Day 23：文档解析质量
### 学习内容
- 文档格式对 RAG 的影响
- PDF / OCR / 表格问题

### 实操任务
测试 2 类文档：
- 纯文本
- PDF

### 输出物
文档解析问题清单

---

## Day 24：建立小型评估集
### 学习内容
- retrieval quality 基础评估

### 实操任务
制作 10 个测试问题和参考答案

### 输出物
RAG mini eval 集合

---

## Day 25：来源展示与回答可解释性
### 学习内容
- 引用来源
- groundedness
- 证据展示

### 实操任务
在回答里加入：
- 来源片段
- 文件名
- 检索条数
- 置信提示

### 输出物
RAG 输出格式 v2

---

## Day 26：RAG 可观测性入门
### 学习内容
- Logs
- Metrics
- Traces

### 实操任务
给项目补最基础的可观测字段日志

### 输出物
日志样例

---

## Day 27：写 README
### 学习内容
- 项目说明文档写法

### 实操任务
为 `高级 RAG v2` 写 README

### 输出物
README 初稿

---

## Day 28：复盘日
### 任务
能讲清楚：

- 我做了哪些升级
- 为什么升级
- 哪些问题解决了
- 哪些问题还没解决

### 输出物
《第 4 周学习总结》

---

# 第 5 周：Agent 基础强化

## 本周目标
把你当前会用的 Agent，提升成“会设计”的水平。

## Day 29：Chain 和 Agent 的区别
### 学习内容
- 什么时候用 chain
- 什么时候用 agent

### 实操任务
分析你当前项目里哪些适合 chain，哪些适合 agent

### 输出物
判断表

---

## Day 30：Tool 设计原则
### 学习内容
- tool 的输入输出设计
- tool 的描述如何影响模型调用

### 实操任务
复盘：

- `longchain\Agent智能体\agent\tools\agent_tools.py`

### 输出物
Tool 设计规范文档

---

## Day 31：ReAct 执行逻辑
### 学习内容
- ReAct 的 reasoning + action 思想

### 实操任务
复盘：

- `longchain\Agent智能体\agent\reActAgent.py`

### 输出物
《我的 ReactAgent 执行流程说明》

---

## Day 32：Middleware 体系
### 学习内容
- before_model
- wrap_tool_call
- dynamic_prompt
- runtime context

### 实操任务
复盘：

- `longchain\Agent智能体\agent\tools\middleware.py`
- `longchain\Agent智能体\中间件.py`

### 输出物
middleware 用法总结

---

## Day 33：Agent 结构化输出
### 学习内容
- 结构化回答
- schema 的价值

### 实操任务
给你的 agent 增加结构化输出格式

### 输出物
Agent 输出 schema v1

---

## Day 34：Agent 状态设计
### 学习内容
- conversation state
- business state
- retrieval state 的区别

### 实操任务
为 agent 列出状态字段

### 输出物
Agent 状态表

---

## Day 35：复盘日
### 任务
你要能讲清：

- 什么是 tool
- middleware 有什么价值
- agent 如何保持稳定
- 为什么结构化输出重要

### 输出物
《第 5 周学习总结》

---

# 第 6 周：LangGraph 入门

## 本周目标
从 `create_agent` 进入真正的 workflow 设计。

## Day 36：LangGraph 概念理解
### 学习内容
- LangGraph 为什么存在
- 和普通 Agent 的关系

### 实操任务
整理概念：
- state
- node
- edge
- route

### 输出物
LangGraph 概念图

---

## Day 37：State 设计
### 学习内容
- 状态对象设计原则

### 实操任务
为你的 Agentic RAG 设计 state

建议至少包括：

- user_query
- rewritten_query
- retrieved_docs
- answer
- route_flag
- logs

### 输出物
Agentic RAG state 设计文档

---

## Day 38：Node 设计
### 学习内容
- 单一职责原则

### 实操任务
设计 5 个节点：

- classify
- retrieve
- rerank
- generate
- finalize

### 输出物
节点清单

---

## Day 39：Conditional Edge 设计
### 学习内容
- 路由判断
- 条件边

### 实操任务
设计条件路由：

- 是否需要检索
- 是否需要工具
- 是否需要澄清问题

### 输出物
路由图

---

## Day 40：Memory / Checkpoint
### 学习内容
- 持久状态
- 中断恢复

### 实操任务
列出 workflow 里适合保存 checkpoint 的位置

### 输出物
Checkpoint 场景清单

---

## Day 41：Human-in-the-loop
### 学习内容
- 人工介入点
- interrupt 思想

### 实操任务
设计 2~3 个人工介入场景

### 输出物
HITL 草图

---

## Day 42：复盘日
### 任务
用自己的话说明 LangGraph 的价值

### 输出物
《第 6 周学习总结》

---

# 第 7 周：做出 LangGraph Agentic RAG

## 本周目标
把 Agent 项目升级成真正可演示的 LangGraph Workflow。

## Day 43：设计项目场景
### 学习内容
- Agentic RAG 与普通 RAG 的区别

### 实操任务
定义流程：
- 用户提问
- 分类
- 检索
- 工具调用
- 生成回答
- 输出结果

### 输出物
项目说明文档 v1

---

## Day 44：实现最小工作流
### 实操任务
先实现：
- 用户输入
- 检索
- 生成回答

### 输出物
最小工作流可运行

---

## Day 45：增加分类节点
### 实操任务
加入简单分类：
- 闲聊
- 知识库问答
- 外部工具调用

### 输出物
分类节点

---

## Day 46：增加工具调用
### 实操任务
接入已有工具：

- 天气
- 用户位置
- 用户 ID
- RAG summarize

### 输出物
工具节点打通

---

## Day 47：增加状态追踪
### 实操任务
记录：
- 当前节点
- 当前路由
- 检索结果数量
- 工具调用记录

### 输出物
Agent trace 输出

---

## Day 48：接入简单 UI
### 实操任务
可以继续用 Streamlit 做演示

### 输出物
可演示的 LangGraph Agentic RAG Demo

---

## Day 49：复盘日
### 任务
你要讲清楚：

- 为什么这个项目要用 LangGraph
- 节点如何路由
- 状态如何流转
- 比普通 chain 强在哪里

### 输出物
《第 7 周学习总结》

---

# 第 8 周：MCP 入门

## 本周目标
把 `longchain\mcp\db_server.py` 从空壳升级成真正项目。

## Day 50：理解 MCP
### 学习内容
- MCP 是什么
- 解决什么问题
- 它和普通工具调用的区别

### 实操任务
写一页自己的理解总结

### 输出物
《MCP 一页纸理解》

---

## Day 51：理解角色和边界
### 学习内容
- server
- client
- tools
- resources
- prompts

### 实操任务
确定自己的 MCP 服务方向：

- 数据库查询
- 文件系统读取
- FAQ 查询

### 输出物
MCP 服务范围定义

---

## Day 52：实现最小 MCP Server
### 学习内容
- FastMCP 基础
- stdio 模式

### 实操任务
完善：
- `longchain\mcp\db_server.py`

先实现一个最小查询工具

### 输出物
最小 MCP server

---

## Day 53：请求与响应设计
### 学习内容
- JSON-RPC 基础
- 参数校验

### 实操任务
定义输入输出格式

### 输出物
工具接口说明

---

## Day 54：Tools 和 Resources 的区别
### 学习内容
- tools 用于执行
- resources 用于读取上下文或资源信息

### 实操任务
给 server 增加一个 resource

### 输出物
MCP server v2

---

## Day 55：实现最小 Client
### 学习内容
- client 如何连接 server

### 实操任务
做一个最小 client 调用示例

### 输出物
client 能调通 server

---

## Day 56：复盘日
### 任务
能讲清：

- MCP 是协议不是单纯框架
- MCP server / client 的作用
- 为什么它适合标准化工具集成

### 输出物
《第 8 周学习总结》

---

# 第 9 周：Agent 集成 MCP

## 本周目标
让你的 Agent 真正通过 MCP 调工具。

## Day 57：设计集成场景
### 学习内容
- agent 与 MCP server 的协作方式

### 实操任务
设计场景：
- 用户问数据库问题
- agent 判断需要查表
- 通过 MCP 查询
- 再组织答案

### 输出物
集成流程图

---

## Day 58：打通最小集成链路
### 实操任务
把 MCP server 接入 agent

### 输出物
最小集成版本

---

## Day 59：异常处理
### 学习内容
- timeout
- fallback
- tool failure

### 实操任务
给 MCP 调用增加异常处理分支

### 输出物
错误处理策略文档

---

## Day 60：安全与约束
### 学习内容
- 资源限制
- 查询白名单
- 输出限制

### 实操任务
加上约束策略

### 输出物
安全约束清单

---

## Day 61：优化工具描述
### 学习内容
- tool description 如何影响 agent 选择

### 实操任务
优化 MCP 工具说明

### 输出物
优化前后对比记录

---

## Day 62：完整演示链路
### 实操任务
完成一次完整业务演示：

- 提问
- agent 判断
- MCP 调用
- 返回结构化数据
- 生成最终回答

### 输出物
MCP 集成 demo

---

## Day 63：复盘日
### 任务
整理项目卡片：

- 项目背景
- 技术方案
- 难点
- 优化点
- 成果

### 输出物
《第 9 周学习总结》

---

# 第 10 周：评估与可观测性

## 本周目标
把项目从“能跑”升级成“能评估、能追踪、能定位问题”。

## Day 64：可观测性基础
### 学习内容
- logs
- metrics
- traces 的区别

### 实操任务
为项目设计观测字段

### 输出物
观测字段表

---

## Day 65：RAG 评估维度
### 学习内容
- 检索相关性
- 回答准确性
- groundedness
- completeness

### 实操任务
建立你的 RAG 评估标准

### 输出物
RAG 评估标准 v1

---

## Day 66：扩展评估集
### 实操任务
把测试问题从 10 个扩到 20 个

### 输出物
小型评估集

---

## Day 67：Agent 评估维度
### 学习内容
- 路由是否正确
- tool 是否选对
- tool 是否过度调用
- workflow 是否稳定
### 实操任务
定义 5 个 Agent 评估问题

### 输出物
Agent mini eval

---

## Day 68：Prompt 版本管理
### 学习内容
- prompt versioning

### 实操任务
给关键 prompt 编版本号：

- v1
- v2
- v3

### 输出物
Prompt 版本记录表

---

## Day 69：做一次问题定位分析
### 学习内容
- case study 思想

### 实操任务
挑一个效果不好的 case，定位问题归因：
- 检索
- prompt
- 模型
- tool
- route

### 输出物
一份 case study

---

## Day 70：复盘日
### 任务
你要能回答：

- 我如何评估 RAG 是否变好
- 我如何知道 Agent 更稳定了
- 我如何定位链路问题

### 输出物
《第 10 周学习总结》

---

# 第 11 周：工程化与作品包装

## 本周目标
把作品做成“可放简历、可放 GitHub、可讲给面试官”的项目。

## Day 71：README 重写
### 学习内容
- 高质量 README 的结构

### 实操任务
重写三个项目的 README：

1. 高级 RAG
2. LangGraph Agentic RAG
3. MCP 集成项目

### 输出物
README 初稿

---

## Day 72：画架构图
### 学习内容
- 架构图表达方式

### 实操任务
为三个项目画架构图

### 输出物
3 张架构图

---

## Day 73：整理目录结构
### 学习内容
- 分层设计
- app / service / model / ui 分离

### 实操任务
整理项目目录

### 输出物
规范化目录结构

---

## Day 74：补测试
### 学习内容
- 单元测试
- 集成测试

### 实操任务
补 3~5 个关键测试：
- query rewrite
- metadata filter
- tool output
- route logic

### 输出物
最小测试集

---

## Day 75：部署基础
### 学习内容
- Docker 基础
- 启动说明

### 实操任务
为主项目写部署说明

### 输出物
部署文档草稿

---

## Day 76：提炼项目成果
### 学习内容
- 成果如何量化表达

### 实操任务
为每个项目写成果描述

### 输出物
简历项目成果描述

---

## Day 77：复盘日
### 任务
检查每个项目是否具备：

- 项目介绍
- 技术栈
- 架构图
- 启动方式
- 核心亮点
- 优化点
- 后续规划

### 输出物
《第 11 周学习总结》

---

# 第 12 周：简历与面试冲刺

## 本周目标
把技术能力转换成求职表达能力。

## Day 78：写第一个项目的简历描述
### 实操任务
写 `高级 RAG 企业知识库` 的简历条目

### 输出物
简历项目 1

---

## Day 79：写第二个项目的简历描述
### 实操任务
写 `LangGraph Agentic RAG` 的简历条目

### 输出物
简历项目 2

---

## Day 80：写第三个项目的简历描述
### 实操任务
写 `MCP Server + Agent Integration` 的简历条目

### 输出物
简历项目 3

---

## Day 81：整理高频面试题
### 实操任务
写 10 个高频问题的答案草稿，例如：

- RAG 和 Fine-tuning 的区别
- 为什么要做 Rerank
- LangChain 和 LangGraph 区别
- MCP 是什么
- 什么时候不该用 Agent
- 如何评估 RAG
- 如何定位 hallucination

### 输出物
面试题答案 v1

---

## Day 82：模拟项目表达
### 实操任务
每个项目练习：
- 5 分钟完整版
- 2 分钟精简版
- 30 秒电梯版

### 输出物
项目讲稿

---

## Day 83：整理最终作品集
### 实操任务
选出最能代表你的 3 个项目，作为求职主作品

### 输出物
最终作品集清单

---

## Day 84：总复盘
### 最终检查清单
你是否已经具备下面 8 项能力：

1. 能讲清楚基础 RAG
2. 能讲清楚高级 RAG 优化
3. 能讲清楚 Agent 工作流
4. 能讲清楚 LangGraph 的价值
5. 能讲清楚 MCP 的作用
6. 能讲清楚评估与可观测性
7. 能讲清楚项目工程化设计
8. 能把项目讲成业务价值

### 输出物
《第 12 周学习总结》  
《12 周总复盘》

---

# 六、推荐学习资料获取方式

## 1. 官方文档优先
建议优先学习：

- LangChain 官方文档
- LangGraph 官方文档
- MCP 官方文档
- Chroma / Milvus / LlamaIndex 官方文档
- Streamlit 官方文档

## 2. 搜索关键词建议

### LangChain / Agent
- LangChain agents tutorial
- LangChain tool calling
- LangChain structured output pydantic
- LangChain middleware runtime context

### LangGraph
- LangGraph StateGraph tutorial
- LangGraph conditional edges
- LangGraph checkpointer
- LangGraph human in the loop
- LangGraph agentic rag

### RAG
- hybrid retrieval tutorial
- rerank RAG
- query rewrite retrieval
- multi query retrieval
- RAG evaluation
- RAG observability

### MCP
- MCP Python server tutorial
- FastMCP example
- MCP stdio http
- MCP sampling
- LangChain MCP integration

### GraphRAG
- Microsoft GraphRAG
- Neo4j GraphRAG
- LlamaIndex GraphRAG

### 评估与可观测性
- LangSmith tracing evaluation
- RAG observability tutorial
- Agent evaluation framework

---

# 七、最值得重点打磨的现有项目

## 项目 1：高级 RAG 企业知识库
基于：
- `longchain\RAG项目`

需要补强：
- hybrid retrieval
- rerank
- metadata filter
- eval
- observability

---

## 项目 2：LangGraph Agentic RAG
基于：
- `longchain\Agent智能体`

需要补强：
- workflow
- state
- route
- structured output
- trace
- UI 展示

---

## 项目 3：MCP Server + Agent 集成
基于：
- `longchain\mcp`

需要补强：
- server
- client
- tools
- resources
- error handling
- agent integration

---

## 项目 4：Paper Writer Agent
基于：
- `longchain\Agent智能体\paper_writer_agent`

适合作为高级作品继续打磨，方向包括：

- 检索优化
- 引文绑定
- workflow 编排
- 论文生成链路
- evidence-aware writing
- 导出与评估

---

# 八、每周复盘模板

你每周都可以复制以下结构做总结：

## 第 X 周学习总结

### 本周学了什么
- 
- 
- 

### 本周做了什么代码实践
- 
- 
- 

### 我现在已经掌握了什么
- 
- 
- 

### 我还不清楚什么
- 
- 
- 

### 下周计划
- 
- 
- 

---

# 九、每日记录模板

## 日期：YYYY-MM-DD

### 今天学了什么
- 

### 它解决什么问题
- 

### 我在项目里怎么用了
- 

### 我还没搞懂什么
- 

### 今天的代码产出
- 

### 明天要做什么
- 

---

# 十、最终求职交付物清单

12 周结束后，你至少应该有以下成果：

## 1. 三个主项目
- 高级 RAG 企业知识库
- LangGraph Agentic RAG
- MCP Server + Agent 集成

## 2. 三份 README
每个项目一份

## 3. 三张架构图
每个项目一张

## 4. 一套面试话术
至少包含：
- 3 个项目长版介绍
- 3 个项目短版介绍
- 10 个高频问题答案

## 5. 一套学习总结
- 每周总结
- 每日笔记
- 技术专题总结

---

# 十一、最后建议

这 12 周里，你最重要的不是“学更多名词”，而是：

- 把已有代码真正打磨成项目
- 把项目补齐工程化
- 把学习变成可表达的能力
- 把技术点串成一条主线

你的最佳路线不是平均分配精力，而是：

**高级 RAG -> LangGraph -> MCP -> 评估与可观测性 -> 工程化 -> 项目包装 -> 简历与面试**

只要你持续按这个节奏推进，你会比单纯刷概念、刷课程的人更容易形成真正的求职竞争力。
