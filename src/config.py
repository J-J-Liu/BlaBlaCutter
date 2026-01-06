"""
配置模块 - 从环境变量和常量中加载配置
"""
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# ============================================================================
# API 配置
# ============================================================================

API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
API_KEY = os.getenv("DASHSCOPE_API_KEY", "")

if not API_KEY:
    raise ValueError(
        "DASHSCOPE_API_KEY not found in environment variables. "
        "Please set it in .env file or environment."
    )

# ============================================================================
# 模型配置
# ============================================================================

# 用于文本分析 (主报告)
MODEL_NAME_TEXT = "qwen3-max"

# 用于图片解析 (图表详解)
MODEL_NAME_IMAGE = "qwen3-vl-plus"

# ============================================================================
# 系统提示词
# ============================================================================

UNIFIED_SYSTEM_PROMPT = (
    "你是一个专业的计算机科学与人工智能论文分析专家。"
    "请根据提供的论文内容和图表进行深入分析。"
)

# ============================================================================
# Mineru PDF 解析服务配置
# ============================================================================

MINERU_API_TOKEN = os.getenv("MINERU_API_TOKEN", "")

if not MINERU_API_TOKEN:
    print("[警告] MINERU_API_TOKEN 未配置，PDF 解析功能将不可用")

MINERU_BASE_URL = "https://mineru.net/api/v4"
MINERU_MODEL_VERSION = "pipeline"  # 可选: "pipeline" 或 "vlm"
