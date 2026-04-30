from agent_core import run_agent

print("===== 智能体已启动（输入 exit 退出）=====")
while True:
    user_input = input("你：")
    if user_input.lower() == "exit":
        break
    res = run_agent(user_input)
    print("\n【智能体返回】")
    print(res)
    print("-" * 50)