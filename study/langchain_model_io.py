# langchain_model_io.py
# model I/O 模块主要的作用：封装模型的输入和输出，主要包含三个子模块：
# 1、模型调用 封装模型调用，包括模型初始化、模型调用、模型销毁等操作
import os  # 标准库：用来从环境变量里读取 .env 加载进来的配置项

import dotenv  # 第三方库 python-dotenv：负责把 .env 文件里的 KEY=VALUE 灌进环境变量
# 下面是 LangChain 1.x 的三条导入路径，分别对应三种角色：
from langchain.chat_models import init_chat_model  # 通用工厂函数：用一行代码按 provider 创建任意聊天模型
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage  # 标准消息类：代表"用户发来的消息"，是消息对象体系的入门类
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_openai import ChatOpenAI           # OpenAI 兼容协议的聊天模型类：百炼兼容端点就走它

# load_dotenv 默认从当前工作目录向上查找 .env；PyCharm 里工作目录是项目根，能读到配置
# 执行后，.env 里的 DASHSCOPE_API_KEY 等键值对就变成了 os.environ 里的一项，后面 os.getenv 才读得到
dotenv.load_dotenv()


def get_llm(type: str = "chat_open_ai"):
    """创建大语言模型对象，两种工厂方式返回同一类模型，底层都是 OpenAI 兼容协议。"""
    # type 是"用哪种方式创建"的开关：两种方式拿到的都是能调用的 ChatOpenAI 实例，能力一致
    if type == "chat_open_ai":
        # 方式一：用 langchain-openai 的 ChatOpenAI 直接构造，配置全部来自 .env
        return ChatOpenAI(
            api_key=os.getenv("DASHSCOPE_API_KEY"),     # 鉴权密钥：请求时放进 Authorization 头
            base_url=os.getenv("DASHSCOPE_BASE_URL"),   # 服务地址：指向百炼的 OpenAI 兼容端点
            model=os.getenv("DASHSCOPE_MODEL"),         # 模型名：决定实际由哪个模型来回答
            temperature=0.3,  # 控制生成文本的随机性，值越高，生成的文本越随机，范围 0-2
        )
    elif type == "init_chat_model":
        # 方式二：用 LangChain 的通用工厂创建模型
        # model_provider 必须显式给出，否则框架无法从 'qwen4-max' 这类自定义模型名推断厂商
        # 指定 openai 后，工厂内部会退回到 ChatOpenAI 来承载本次配置，返回的仍是同一个类
        return init_chat_model(
            api_key=os.getenv("DASHSCOPE_API_KEY"),
            base_url=os.getenv("DASHSCOPE_BASE_URL"),
            model_provider="openai",                    # 关键：告诉工厂用 OpenAI 兼容协议去创建
            model=os.getenv("DASHSCOPE_MODEL"),
            temperature=0.3,  # 同上，控制生成文本的随机性
        )


def llm_invoke(llm):
    """
    模型调用，统一了调用方式：invoke / stream
    invoke 接受四种等价的输入形态，输出应彼此相近。
    """
    # invoke 是同步阻塞调用：发一个请求、等模型整段生成完、返回一个 AIMessage 对象
    # 下面四种传参方式会被框架归一化成同一套内部消息格式，所以效果一样，都用 .content 取正文
    # 方式1：传递字符串，框架内部会自动包成一条 HumanMessage
    resp = llm.invoke("帮我介绍一下广州好玩的地方？")
    print(resp.content)        # resp 是 AIMessage，content 属性就是模型回答的纯文本
    print("--" * 40)           # 打印一条分隔线，隔开四次调用的输出

    # 方式2：传递 OpenAI 风格的字典列表，role/content 键值对
    messages = [
        {"role": "user", "content": "帮我介绍一下广州好玩的地方？"}   # role 决定这条消息的身份
    ]
    resp2 = llm.invoke(messages)
    print(resp2.content)
    print("--" * 20)

    # 方式3：传递元组列表，(角色, 内容) 二元组，可带 system 消息设定人设
    messages2 = [
        ("system", "请用中文回答问题"),                       # system 消息：给模型设定全局行为约束
        ("user", "帮我介绍一下广州好玩的地方？")               # user 消息：本轮用户提问
    ]
    resp2 = llm.invoke(messages2)
    print(resp2.content)
    print("--" * 20)

    # 方式4：传递消息对象列表，LangChain 标准形态，类型信息最完整
    messages3 = [
        HumanMessage(content="帮我介绍一下广州好玩的地方？")   # 用类构造，角色由类名决定
    ]
    resp3 = llm.invoke(messages3)
    print(resp3.content)
    print("--" * 20)


def llm_stream(llm):
    """
    模型调用，统一了调用方式：invoke / stream
    stream 边生成边返回增量片段，形成打字机效果。
    """
    # 方式1：传递字符串
    # 与 invoke 的区别：stream 立即返回一个迭代器，模型每生成一片就产出一个 chunk，不必等整段结束
    resp = llm.stream("帮我介绍一下广州好玩的地方？")
    # 每片 chunk 是一段增量文本，end="" 让字接在同一行，flush=True 立即刷新到屏幕
    # 默认 print 会在末尾换行并且可能缓冲，这里去掉换行、强制刷新，才有逐字"蹦出来"的效果
    for chunk in resp:
        print(chunk.content, end="", flush=True)


def model_call(city: str = "广州"):
    # 串联 Model I/O 的前两段：Format（model_input）产出的 messages → Predict（invoke）调用模型
    llm = get_llm()                        # 造模型对象（不联网）
    messages = model_input(city)           # ① Format：模板填变量，产出 messages 列表
    resp = llm.invoke(messages)            # ② Predict：把 messages 交给模型调用
    print(f"{city}:", model_output(resp))  # ③ Parse：从 AIMessage 取正文并打印
    print("--" * 20)


# 2、模型输入 提示词
def model_input(city: str = "广州"):
    """模型输入（Format 段）：用提示词模板把变量填进去，返回可直接调用模型的消息列表。"""
    # from_messages：用 (角色, 内容) 列表构造模板，等价于给模型准备一份固定格式的提问稿
    # {city} 是占位符：构造模板时不填值，调用 format_messages 时才传进来，同一份模板可复用
    prompt = ChatPromptTemplate.from_messages([
        ("system", "请用中文回答问题"),
        ("user", "帮我介绍一下{city}好玩的地方？"),
    ])
    # format_messages：把 city 填进占位符，产出标准消息对象列表 [SystemMessage, HumanMessage]
    # 这个列表正好是 llm.invoke 的合法入参，效果与 llm_invoke 里手写元组列表等价，但内容可变
    return prompt.format_messages(city=city)

# 3、模型输出 格式化输出
def model_output(resp):
    return resp.content


if __name__ == '__main__':
    # 这一行是入口保护：只有直接运行本文件时，下面的代码才执行；被别的文件 import 时不执行

    # ① 完整流程（Format → Predict → Parse）：同一模板换不同城市各调一次，体现动态变量 city
    model_call("广州")
    model_call("上海")

    # ② 调用形态的对比演示：四种输入形态（llm_invoke）+ 流式输出（llm_stream）
    # 模型对象可以复用，创建一次即可（创建本身不联网，调用才发请求）
    llm = get_llm()
    llm_invoke(llm)
    llm_stream(llm)
    # print(get_llm("init_chat_model"))   # 验证第二种工厂方式能创建模型（打印的是对象本身）
