import sys
from pathlib import Path

# 将 src 目录添加到 Python 路径
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from langchaintest.graphs.graph import agent

def print_token_usage(message, total_tokens=0):
    """打印 token 使用情况。"""
    if hasattr(message, 'usage_metadata') and message.usage_metadata:
        usage = message.usage_metadata
        input_tokens = usage.get('input_tokens', 0)
        output_tokens = usage.get('output_tokens', 0)
        total = input_tokens + output_tokens
        print(f"  Token 使用: 输入={input_tokens}, 输出={output_tokens}, 总计={total}")
        return total_tokens + total
    return total_tokens

def main():
    print("正在运行 LangChain Agent 演示...")

    # `thread_id` 是给定对话的唯一标识符。
    config = {"configurable": {"thread_id": "1"}}

    total_tokens = 0

    question = "外面天气怎么样？"
    print(f"问题: {question}")
    response = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config=config
    )

    print("回复:", response['messages'][-1].content)
    total_tokens = print_token_usage(response['messages'][-1], total_tokens)

    # 继续对话
    question = "谢谢！"
    print(f"问题: {question}")
    response = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config=config
    )

    print("回复:", response['messages'][-1].content)
    total_tokens = print_token_usage(response['messages'][-1], total_tokens)

    print(f"\n本次对话总共消耗 Token: {total_tokens}")


if __name__ == "__main__":
    main()
