from skills.login.scripts.login_skill import execute_login

# 大模型系统工具清单（标准格式）
SKILLS = [
    {
        "type": "function",
        "function": {
            "name": "execute_login",
            "description": "执行Web系统登录自动化测试，支持正常登录/全部场景测试，自动生成测试报告",
            "parameters": {
                "type": "object",
                "properties": {
                    "scene": {
                        "type": "string",
                        "enum": ["normal", "all"],
                        "description": "normal=仅正常登录，all=全部登录场景"
                    }
                },
                "required": ["scene"]
            }
        }
    }
]

# 函数映射
SKILL_MAP = {
    "execute_login": execute_login
}