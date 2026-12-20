import os

# # 本机代理会把国内百炼请求也劫持掉（报 502），这里在本进程内清掉代理设置。
# # os.environ 的修改只在当前脚本运行时生效，不改变系统或其他程序的代理配置。
# for _k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy"):
#     os.environ.pop(_k, None)

from dotenv import load_dotenv
from openai import OpenAI

def aliyun_chat_text():
    # .env 位于项目根目录（study 的上一级），显式指定路径加载配置。
    load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

    client = OpenAI(
        api_key=os.getenv("ALIYUN_API_KEY"),
        base_url=os.getenv("ALIYUN_BASE_URL"),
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
            model=os.getenv("ALIYUN_MODEL"),
            messages=messages,
        )
        reply = completion.choices[0].message.content
        print("模型:", reply)

        # 把模型回复也加入历史，下一轮才能记住上文
        messages.append({"role": "assistant", "content": reply})

def aliyun_chat_stream():
    load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

    client = OpenAI(
        api_key=os.getenv("ALIYUN_API_KEY"),
        base_url=os.getenv("ALIYUN_BASE_URL"),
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

        # stream=True：让接口以分片形式逐步返回，而不是一次性返回完整文本
        completion = client.chat.completions.create(
            model=os.getenv("ALIYUN_MODEL"),
            messages=messages,
            stream=True,
        )

        # delta.content 是本片新增文本，为 None 表示该片没有文本内容
        print("模型:", end="", flush=True)
        reply = ""
        for chunk in completion:
            if not chunk.choices:
                continue
            token = chunk.choices[0].delta.content
            if token:
                print(token, end="", flush=True)
                reply += token
        print()  # 流式输出结束后补一个换行

        # 把分片累积成的完整回复加入历史，下一轮才能记住上文
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    print("选择模式：1 = 普通输出，2 = 流式输出")
    choice = input("请输入 1 或 2（默认 1）: ").strip()
    if choice == "2":
        aliyun_chat_stream()
    else:
        aliyun_chat_text()
