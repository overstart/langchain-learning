"""配置文件。"""
import os
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

# 获取项目根目录（config 目录的父目录）
PROJECT_ROOT = Path(__file__).parent

# 加载 .env 文件
env_file = PROJECT_ROOT.parent / ".env"
if env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(env_file)


@dataclass
class Settings:
    """应用配置。"""
    # 模型配置
    model_name: str = "glm-4.7"
    model_provider: str = "openai"
    base_url: str = "https://open.bigmodel.cn/api/paas/v4"
    api_key: str = ""  # 请从环境变量或 .env 文件中设置

    # 其他配置
    timeout: int = 120

    @classmethod
    def from_env(cls) -> "Settings":
        """从环境变量加载配置。"""
        return cls(
            model_name=os.getenv("MODEL_NAME", cls.model_name),
            model_provider=os.getenv("MODEL_PROVIDER", cls.model_provider),
            base_url=os.getenv("BASE_URL", cls.base_url),
            api_key=os.getenv("API_KEY", cls.api_key),
            timeout=int(os.getenv("TIMEOUT", cls.timeout)),
        )


settings = Settings.from_env()