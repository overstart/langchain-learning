"""工具函数模块。"""
from pathlib import Path


def get_project_root() -> Path:
    """获取项目根目录。
    
    无论从项目中的哪个文件调用，都能正确返回项目根目录。
    
    Returns:
        Path: 项目根目录路径
    """
    # 从当前文件开始，向上查找包含 pyproject.toml 的目录
    current = Path(__file__).resolve()
    for parent in [current, *current.parents]:
        if (parent / "pyproject.toml").exists():
            return parent
    # 如果找不到，返回当前文件的父目录（src）的父目录
    return current.parent.parent.parent


PROJECT_ROOT = get_project_root()