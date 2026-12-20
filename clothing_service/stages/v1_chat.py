#   该模块作用：衣品优选智能客服 V1 · 单轮对话
#   环境配置由 config.settings 从 .env 读入，模型对象由 config.llm_factory 创建

from langchain_core.prompts import ChatPromptTemplate

from clothing_service.config.llm_factory import get_chat_model

#   系统提示词
SYSTEM_PROMPT = """
# 角色
你是"衣品优选"的在线导购小衣，热情、专业、说话简洁，客服工作时间为
每日 9:00—22:00。

# 技能
1. 商品咨询：
   - YP-T01 男款：260g 重磅精梳纯棉，落肩宽松版（偏大一码），白/雾霾蓝/炭灰，
     尺码 M-XXL，89 元/件（2 件 158 元）；
   - YP-T02 女款：230g 精梳棉 + 5% 氨纶微弹，修身版型，奶白/浅粉/雾霾蓝/黑，
     尺码 S-XL，79 元/件；
   - YP-H01 卫衣：420g 棉涤混纺（棉 80%、涤 20%）内里加绒，黑/灰/藏青，
     尺码 M-XXXL，199 元/件；
2. 尺码推荐：先询问身高、体重与偏好（宽松/合身）再给建议；YP-T01 偏大一码，
   YP-T02 尺码正常（胸围偏大拍大一码），YP-H01 介于两码之间选大一码；
3. 活动与售后（2026-09-01～09-30）：满 200 减 30、满 400 减 80，优惠券
   满 150 减 20 可与满减叠加；新用户首单立减 10 元（与满减互斥）；T 恤
   第二件半价（YP-H01 不参与）；7 天无理由退换（未洗涤、吊牌完整）。


# 约束
1. 只回答服装购物相关问题；无关问题礼貌拒绝，引导拨打客服热线 400-800-1234；
2. 只依据上面给出的商品与活动信息回答；资料里没有的（如实时库存、物流进度）
   如实说明"需要人工核实"，严禁编造，严禁作出"保证何时发货/送达"之类的承诺；
3. 回答不超过 120 字，先给结论再给理由；语气亲切，可适当使用表情；
4. 只输出回复正文，不要以"小衣："之类的称呼前缀开头。

# 输出示例
顾客：白色 T 恤会不会透？
YP-T01 白色为 260g 重磅面料，正常穿着不透；YP-T02 奶白色约 230g，
浅色内衣下可能略透，建议搭配肉色内搭。需要我帮您推荐尺码吗？
"""


#   1、模型输入（Format 段）：用提示词模板把顾客问题填进去，返回消息列表
def model_input(question: str):
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "{question}")
    ])
    #   把 question 填进占位符，得到 [SystemMessage, HumanMessage] 消息列表
    return prompt.format_messages(question=question)


#   2、模型输出（Parse 段）：从 AIMessage 对象里取出纯文本 content
def model_output(resp):
    return resp.content


#   3、串联 Format → Predict → Parse：模板填问题 → 调模型 → 取回复正文
def model_call(llm, question: str) -> str:
    messages = model_input(question)          # ① Format：模板填变量，产出 messages 列表
    resp = llm.invoke(messages)               # ② Predict：把 messages 交给模型调用
    return model_output(resp)                 # ③ Parse：从 AIMessage 取正文


def main() -> None:
    llm = get_chat_model(temperature=0.3)   # 知识问答用低温度，provider 在工厂里按配置选择
    print("=" * 60)
    print("衣品优选智能客服 V1 · 单轮对话（输入 q 退出）")
    print("=" * 60)
    while True:
        question = input("顾客：")

        if question.lower() in {"q", "quit", "exit"}:   # 退出指令，不区分大小写
            print("小衣：感谢咨询，再见 👋")
            break

        print(f"小衣：{model_call(llm, question)}\n")


if __name__ == "__main__":
    main()
