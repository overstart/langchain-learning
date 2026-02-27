from dataclasses import dataclass

# 这里使用 dataclass，但也支持 Pydantic 模型。
@dataclass
class ResponseFormat:
    """Agent 的响应格式。"""
    # 幽默风趣的回复（必填）
    punny_response: str
    # 如果有可用的天气信息
    weather_conditions: str | None = None