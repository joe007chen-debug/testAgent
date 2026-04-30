import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from skill_registry import SKILLS, SKILL_MAP

load_dotenv()
client = OpenAI(api_key=os.getenv("LLM_API_KEY"), base_url=os.getenv("LLM_BASE_URL"))
model = os.getenv("LLM_MODEL_NAME")

def run_agent(prompt):
    # ✅ 真正标准系统提示（不塞任何Skill文档）
    system_prompt = """
    你是一个自动化测试智能体。
    你拥有工具调用能力。
    如果用户需求需要执行测试，请直接调用对应的工具函数。
    不需要解释，不需要闲聊，直接完成任务。
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ]

    # ✅ 大模型自己看 SKILLS，自己决定要不要调用
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=SKILLS,
        temperature=0.1
    )

    msg = response.choices[0].message

    # ✅ 大模型如果决定调用 → 自动执行
    if msg.tool_calls:
        tool = msg.tool_calls[0]
        func_name = tool.function.name
        args = json.loads(tool.function.arguments)

        # 执行技能
        result = SKILL_MAP[func_name](**args)

        return {
            "skill": func_name,
            "params": args,
            "report": result
        }

    return {"response": msg.content}