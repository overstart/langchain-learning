# LangChain 学习项目

一个用于学习和实践 LangChain 框架的示例项目，展示了如何构建一个具备工具调用能力的智能 Agent。

## 功能特性

- 🤖 **智能 Agent**：基于 LangChain 的 ReAct 模式构建的对话式 Agent
- 🔧 **工具调用**：集成自定义工具（天气查询、位置获取）
- 💾 **记忆管理**：使用 LangGraph 的 Checkpointer 实现对话记忆
- 🎭 **个性化回复**：带有幽默风格的天气预报员角色设定
- 📊 **Token 统计**：实时监控对话的 Token 消耗

## 技术栈

- **框架**：LangChain 1.2.10, LangGraph 1.0.9
- **语言模型**：支持多种 Chat 模型（通过 `init_chat_model` 配置）
- **包管理**：uv + pip
- **Python**：3.14.3

## 项目结构

```
langchain/
├── config/              # 配置文件
│   └── settings.py      # 项目设置（API Key、模型配置等）
├── src/
│   └── langchaintest/   # 源代码
│       ├── agents/      # Agent 实现
│       ├── memory/      # 记忆管理
│       ├── models/      # 模型配置
│       ├── prompts/     # 系统提示词
│       ├── tools/       # 工具定义
│       └── schemas/     # 数据结构定义
├── main.py              # 程序入口
├── requirements.txt     # Python 依赖
├── pyproject.toml       # 项目配置
└── run.sh               # 快速启动脚本
```

## 快速开始

### 环境准备

1. 克隆项目：
```bash
git clone <repository-url>
cd langchain
```

2. 创建虚拟环境：
```bash
uv venv
source .venv/bin/activate  # Linux/Mac
# 或
.venv\Scripts\activate     # Windows
```

3. 安装依赖：
```bash
uv pip install -r requirements.txt
```

4. 配置环境变量：
复制 `.env.example` 为 `.env` 并填写你的 API Key：
```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 API Key 和模型配置
```

### 运行项目

使用 uv 运行：
```bash
uv run python main.py
```

或使用启动脚本：
```bash
chmod +x run.sh
./run.sh
```

## 示例对话

```
问题: 外面天气怎么样？
回复: 哎呀，深圳的天气真是"晴"不自禁啊！☀️
外面永远是阳光明媚，简直比我的笑容还要灿烂呢！...

问题: 谢谢！
回复: 不客气！😊
能帮到您是我的**"晴"**之所至！...
```

## 自定义配置

### 修改模型

编辑 `config/settings.py`：
```python
settings.model_name = "gpt-4"
settings.model_provider = "openai"
settings.base_url = "https://api.openai.com/v1"
settings.api_key = "your-api-key"
```

### 添加新工具

在 `src/langchaintest/tools/tools.py` 中添加：
```python
from langchain_core.tools import tool

@tool
def your_tool_name(param: str) -> str:
    """工具描述"""
    return "结果"
```

然后在 `src/langchaintest/agents/agent.py` 中导入并添加到 tools 列表。

### 修改系统提示词

编辑 `src/langchaintest/prompts/system-prompt.md` 文件。

## 依赖管理

- **uv**：用于快速依赖解析和安装
- **pip**：标准 Python 包管理器
- **uv.lock**：uv 生成的依赖锁文件（已加入 .gitignore）

## 开发注意事项

- Python 版本要求：>= 3.14
- 使用 `create_agent` 替代已弃用的 `create_react_agent`
- Pydantic V1 在 Python 3.14 中已不兼容，langchain-core 的相关警告不影响功能

## License

MIT

## 贡献

欢迎提交 Issue 和 Pull Request！