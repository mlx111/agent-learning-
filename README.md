# longchain（AI Agent / RAG / MCP 作品集仓库）

你可以把这个仓库理解成：**把“会写 demo”升级成“能拿去面试讲的项目”** 的训练场。

目前仓库里主要有 3 条主线：

- **生产级 RAG 系统**（从基础 RAG 升级：改写、过滤、重排、事实核验、评估）
- **生产级 Agent 服务**（LangGraph 工作流 + Tool Calling + 记忆 + 人工审核 + API 服务化）
- **MCP 工具接入**（让 Agent 能调用外部工具/资源）

另外有一个完成度较高的参考作品：`paper_writer_agent`（写论文的多阶段 Agent）。

---

## 你现在最推荐的路线（按顺序）

1. **先做 RAG**：把 `RAG项目` 从“能跑”升级成“可解释、可评估、可观测”
2. **再做 Agent 服务**：把 `Agent智能体` 升级成 LangGraph + FastAPI 的服务
3. **再补 MCP / Redis / PostgreSQL / HITL**：变成“像公司里能用”的形态

更详细路线图在：
- `项目路线图_生产级Agent与RAG.md`
- `AI_Agent_RAG_求职学习计划_12周.md`

---

## 仓库目录速览（你先认识这些就够了）

- `Agent智能体/`：Agent 方向的主目录（工具、middleware、Streamlit 界面等）
- `RAG项目/`：RAG 方向的主目录（入库、向量检索、问答链、历史会话等）
- `mcp/`：MCP 的起步代码（Server 入口）
- `Agent智能体/paper_writer_agent/`：论文写作 Agent（相对完整的参考项目）

---

## 快速开始（先把“跑起来”）

### 1) 准备 Python

建议用 Python 3.10+（如果你不知道怎么装，告诉我“我电脑还没装 Python”，我会按你的 Windows 版本一步步带你装）。

### 2) 运行论文写作 Agent（推荐先跑这个，反馈最直观）

说明文档在：`Agent智能体/paper_writer_agent/README.md`

一般步骤是：

1. 安装依赖（在它目录里通常有 `requirements.txt`）
2. 设置环境变量 `DASHSCOPE_API_KEY`（通义千问的 key）
3. 启动：

```bash
streamlit run paper_writer_agent/app.py
```

它会产出：
- `manuscript.md`
- `references.bib`

### 3) 运行 Agent 或 RAG（下一步我会帮你补“统一的一键启动方式”）

因为目前仓库是“多个学习项目拼在一起”，每个目录启动方式可能不同。
下一步我们会把它们整理成两个清晰的可交付项目（每个项目都有自己的 `README.md`、依赖文件、启动命令、API 文档）。

---

## 你可以直接对我说的 3 种需求（最常见）

- **“我想先做 RAG 项目”**：我会把 `RAG项目` 重构成生产级 pipeline，并补齐评估与可观测性
- **“我想先做 Agent 服务”**：我会用 `FastAPI + LangGraph` 搭一个可部署的 `/chat` 服务，并加记忆/审核/任务状态
- **“我只想先把某个脚本跑通”**：你把报错复制给我，我会直接定位并修好

---

## 下一步（我会主动推进）

我接下来会先做两件事，让你不用懂代码也能玩起来：

1. 在根目录补一个“统一入口”的启动说明（以及最小依赖安装方式）
2. 扫一遍 `Agent智能体/`、`RAG项目/` 的入口文件，整理成“你点哪里就能运行”的结构

在此之前，你只要回答我一句就行：

**你现在最想先做哪一个？**
- A. 做“生产级 RAG 系统”（更适合先拿来写简历亮点）
- B. 做“生产级 Agent 服务”（更像企业内部助手）
- C. 先把 `paper_writer_agent` 跑通（最快看到成果）

