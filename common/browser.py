from playwright.sync_api import sync_playwright

class Browser:
    CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    @staticmethod
    def get():
        p = sync_playwright().start()
        browser = p.chromium.launch(executable_path=Browser.CHROME_PATH, headless=False)
        page = browser.new_page()
        return p, browser, page

    @staticmethod
    def close(p, browser):
        browser.close()
        p.stop()