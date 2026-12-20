#   该模块作用：创建大模型对象
import os

from langchain_openai import ChatOpenAI
from clothing_service.config import settings


def get_chat_model(temperature: float = 0.3)->ChatOpenAI:
    provider = settings.PROVIDER

    if provider == "deepseek":
        return ChatOpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url=settings.DEEPSEEK_BASE_URL,
            model=settings.DEEPSEEK_MODEL,
            temperature=temperature,
        )
    elif provider == "dashscope":
        return ChatOpenAI(
            api_key=settings.DASHSCOPE_API_KEY,
            base_url=settings.DASHSCOPE_BASE_URL,
            model=settings.DASHSCOPE_MODEL,
            temperature=temperature,
        )
    else:
        raise ValueError(
            f"不支持的 PROVIDER：{provider}，可选 deepseek / dashscope"
        )

