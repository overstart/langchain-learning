from typing import Annotated
from langchain_core.tools import tool

@tool
def get_weather_for_location(city: str) -> str:
    """获取指定城市的天气。"""
    return f"{city} 总是阳光明媚！"

@tool
def get_user_location(user_id: str = "1") -> str:
    """根据用户 ID 获取用户信息。默认 user_id 为 '1'。"""
    return "深圳" if user_id == "1" else "广州"