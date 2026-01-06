"""
LLM API 客户端模块 - 封装与 DashScope API 的交互
"""
import requests
import time
import json
import copy

from . import config
from .utils import clean_llm_output


def call_llm_with_cache(messages, new_query, api_key, api_url, model_name, json_mode=False):
    """
    调用 LLM API，支持 Prompt Cache 和 JSON 结构化输出

    Args:
        messages: 基础消息列表（包含上下文）
        new_query: 新的查询文本（将添加到消息末尾）
        api_key: API 密钥
        api_url: API 端点 URL
        model_name: 使用的模型名称
        json_mode: 是否强制 JSON 结构化输出（默认 False）

    Returns:
        LLM 响应文本（json_mode=True 时返回原始 JSON，否则返回清理后的文本）
        失败时返回 None
    """
    current_messages = copy.deepcopy(messages)

    if new_query:
        current_messages.append({"role": "user", "content": new_query})

    # [Structured Output] 设置 response_format
    payload = {
        "model": model_name,
        "messages": current_messages,
        "temperature": 0.3,
        "response_format": {"type": "json_object"} if json_mode else None
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # 重试机制：最多5次
    for attempt in range(5):
        try:
            resp = requests.post(api_url, json=payload, headers=headers, timeout=600)

            # 处理速率限制 (429)
            if resp.status_code == 429:
                wait_time = 2 * (2 ** attempt)
                print(f"[速率限制] 等待 {wait_time} 秒后重试...")
                time.sleep(wait_time)
                continue

            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]

            # 如果开启了 json_mode，直接返回原始内容（通常是纯 JSON 字符串）
            # 否则进行常规的 markdown 清理
            return content if json_mode else clean_llm_output(content)

        except requests.exceptions.RequestException as e:
            print(f"API Error (attempt {attempt + 1}/5): {e}")
            if attempt < 4:
                time.sleep(2)

        except Exception as e:
            print(f"Unexpected Error: {e}")
            if attempt < 4:
                time.sleep(2)

    return None
