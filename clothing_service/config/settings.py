#   该模块作用：读取.env文件中的环境变量配置到内存变量中

import os

import dotenv
dotenv.load_dotenv()


#   当前使用的模型厂商：读 .env 里的 MODEL_PROVIDER，未配置时默认 dashscope
PROVIDER = os.getenv("MODEL_PROVIDER", "dashscope")

DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL")

DASHSCOPE_MODEL = os.getenv("DASHSCOPE_MODEL")
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
DASHSCOPE_BASE_URL = os.getenv("DASHSCOPE_BASE_URL")
