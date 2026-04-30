class Assertor:

    @staticmethod
    def check_page_and_element(
        page,
        check_url_contains=None,  #  URL包含什么
        expect_selector=None,     #  要等待的元素
        timeout=10000
    ):
        """
        通用断言：等待页面加载 + 校验URL + 等待元素出现
        登录、菜单跳转、页面切换都能用
        """
        try:
            # 1. 等待页面稳定
            page.wait_for_load_state("networkidle", timeout=timeout)

            # 2. 如果有新标签页，自动切换过去
            all_pages = page.context.pages
            if len(all_pages) > 1:
                page = all_pages[-1]

            # 3. 校验 URL（可选）
            if check_url_contains:
                current_url = page.url
                if check_url_contains not in current_url:
                    return False, f"URL不匹配 → 当前URL: {current_url}"

            # 4. 等待元素出现（可选）
            if expect_selector:
                page.wait_for_selector(expect_selector, timeout=timeout)

            return True, "断言成功"

        except Exception as e:
            return False, f"断言失败: {str(e)}"