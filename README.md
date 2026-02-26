# my-agent

基于 LangChain 和 LangGraph 构建的智能搜索代理和技能管理系统。

## 功能特性

- **智能搜索** - 集成 Tavily Search API 进行网络搜索
- **大语言模型** - 使用字节跳动豆包大模型（Doubao）
- **工具调用** - 通过 LangChain Tools 系统实现功能扩展
- **代理工作流** - 基于 LangGraph 构建智能代理执行图
- **技能系统** - 支持加载和执行 Python/JavaScript 技能（遵循 Anthropic Skills 风格）
- **沙箱执行** - 安全的技能脚本执行环境

## 技术栈

- **框架**: LangChain + LangGraph
- **模型**: 字节跳动豆包大模型（Doubao Seed）
- **搜索 API**: Tavily Search API
- **包管理**: UV
- **Python**: 3.12+
- **JavaScript**: Node.js (可选，用于 JS 技能)

## Agents

| Agent | 描述 | 工具 |
|-------|------|------|
| `search_agent` | 智能搜索代理 | 搜索 + 技能管理 |
| `lead_agent` | 技能管理代理 | 技能列表、加载、执行 |

## 快速开始

### 1. 安装依赖

```bash
make install
# 或
uv sync
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并配置以下变量：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```
TAVILY_API_KEY=your_tavily_api_key
DOUBAO_API_KEY=your_doubao_api_key
```

### 3. 启动开发服务器

```bash
make dev
```

## 技能系统

### 技能目录结构

```
skills/
├── calculator/
│   ├── SKILL.md              # 技能元数据（YAML frontmatter）
│   └── calculator.py         # Python 实现
└── text-utils/
    ├── SKILL.md              # 技能元数据
    └── text-utils.js         # JavaScript 实现
```

### SKILL.md 格式

```markdown
---
name: skill-name
description: 技能描述
---

# Skill Name

使用说明...
```

### 可用技能

- **calculator** - 数学计算器（Python）
  - 操作: add, subtract, multiply, divide, power, percentage
- **text-utils** - 文本处理工具（JavaScript）
  - 操作: uppercase, lowercase, capitalize, reverse, count, truncate, slugify, extract-emails

## 项目结构

```
my-agent/
├── src/my_agent/
│   ├── agents/
│   │   ├── search_agent.py    # 搜索代理
│   │   └── lead_agent.py      # 技能管理代理
│   ├── model/
│   │   └── chat_model.py       # 聊天模型配置
│   ├── tools/
│   │   ├── search_tool.py      # 搜索工具
│   │   ├── skills_tool.py      # 技能管理工具
│   │   └── execute_skill_tool.py  # 技能执行工具
│   └── sandbox/
│       └── sandbox.py          # 脚本沙箱执行
├── skills/                      # 技能目录
│   ├── calculator/
│   └── text-utils/
├── pyproject.toml               # 项目配置
├── langgraph.json               # LangGraph 配置
└── Makefile                     # 构建脚本
```

## 主要依赖

- `langchain[openai]` - LangChain 核心库
- `langgraph` - LangChain 图计算框架
- `langchain-mcp-adapters` - MCP 适配器
- `tavily-python` - Tavily 搜索 API 客户端
- `python-dotenv` - 环境变量管理

## License

MIT
