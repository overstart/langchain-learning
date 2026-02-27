from pathlib import Path
import sys

from langchain.chat_models import init_chat_model

# 获取项目根目录
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent

# 添加项目根目录到 Python 路径
sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import settings

model = init_chat_model(
    model=settings.model_name,
    model_provider=settings.model_provider,
    base_url=settings.base_url,
    api_key=settings.api_key
)