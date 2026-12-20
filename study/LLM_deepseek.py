# Please install OpenAI SDK first: `pip3 install openai` and `pip3 install python-dotenv`
import os
from dotenv import load_dotenv
from openai import OpenAI

# .env 位于项目根目录（study 的上一级），显式指定路径加载配置。
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)

# 保存完整对话历史，实现多轮上下文
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
]

print("开始聊天，输入 exit 或 quit 退出。")
while True:
    user_input = input("你: ")
    if user_input.strip().lower() in ("exit", "quit"):
        break

    # 把本轮输入加入对话历史
    messages.append({"role": "user", "content": user_input})

    completion = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL"),
        messages=messages,
    )
    reply = completion.choices[0].message.content
    print("模型:", reply)

    # 把模型回复也加入历史，下一轮才能记住上文
    messages.append({"role": "assistant", "content": reply})
