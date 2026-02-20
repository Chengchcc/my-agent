# my-agent

基于 LangChain 和 LangGraph 构建的智能搜索代理。

## 功能特性

- **智能搜索** - 集成 Tavily Search API 进行网络搜索
- **大语言模型** - 使用字节跳动豆包大模型（Doubao）
- **工具调用** - 通过 LangChain Tools 系统实现功能扩展
- **代理工作流** - 基于 LangGraph 构建智能代理执行图

## 技术栈

- **框架**: LangChain + LangGraph
- **模型**: 字节跳动豆包大模型（Doubao Seed）
- **搜索 API**: Tavily Search API
- **包管理**: UV
- **Python**: 3.12+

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

## 项目结构

```
my-agent/
├── src/my_agent/
│   ├── agents/
│   │   └── search_agent.py    # 搜索代理实现
│   ├── model/
│   │   └── chat_model.py       # 聊天模型配置
│   └── tools/
│       └── search_tool.py      # 搜索工具实现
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
