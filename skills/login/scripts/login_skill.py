from common.browser import Browser
from common.assertor import Assertor
from common.reporter import ReportGenerator

# ===================== 登录场景配置 =====================
LOGIN_SCENES = [
    {
        "scene": "正常登录",
        "user": "6494046@qq.com",
        "pwd": "1qaz2wsx3EDC!",
        "validcode":"111111",
        "check_url": "/workbench",
        "assert_ele": None,
        "timeout": 8000
    },
    {
        "scene": "密码错误",
        "user": "6494046@qq.com",
        "pwd": "w1qaz2wsx3EDC!",
        "validcode":"111111",
        "check_url": None,
        "assert_ele": "div:has-text('账号或密码错误')",
        "timeout": 3000
    }
]

LOGIN_URL = "http://192.168.110.251:9527/#/login"
USER_INPUT = "input[placeholder*='请输入邮箱']"
PWD_INPUT = "input[type='password']"
VALIDCODE_INPUT = "input[placeholder='请输入6位数字验证码']"
LOGIN_BTN = "button:has-text('登录'), button[type='submit']"
# =======================================================


def execute_login(scene="normal"):

    results = []

    scenes = [LOGIN_SCENES[0]] if scene == "normal" else LOGIN_SCENES

    for s in scenes:
        p, browser, page = Browser.get()
        page.goto(LOGIN_URL)
        page.fill(USER_INPUT, s["user"])
        page.fill(PWD_INPUT, s["pwd"])
        page.fill(VALIDCODE_INPUT, s["validcode"])
        page.click(LOGIN_BTN)

        ok, msg = Assertor.check_page_and_element(
            page=page,
            check_url_contains=s["check_url"],
            expect_selector=s["assert_ele"],
            timeout=s["timeout"]
        )

        results.append({
            "场景": s["scene"],
            "结果": "成功" if ok else "失败",
            "断言信息": msg,
            "是否通过": ok
        })
        Browser.close(p, browser)


    return ReportGenerator.create_report("login", results)