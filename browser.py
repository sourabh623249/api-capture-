from playwright.async_api import async_playwright
from config import *
from utils import wait
from interceptor import NetworkInterceptor

async def run_browser(reg_no, mobile):
    interceptor = NetworkInterceptor()

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=HEADLESS,
            args=CHROMIUM_ARGS
        )

        context = await browser.new_context(
            viewport={"width": 360, "height": 640},
            user_agent=MOBILE_UA
        )

        page = await context.new_page()
        await interceptor.attach(page)

        await page.goto(PAGE_URL, timeout=PAGE_TIMEOUT)

        await page.fill('input[placeholder="Enter Mobile No."]', mobile)
        await page.fill('input[placeholder="Registration No."]', reg_no)

        await page.check('input[type="checkbox"]')
        await page.click("text=GET QUOTE")

        await wait(WAIT_AFTER_SUBMIT)

        await browser.close()

    return {
        "requests": interceptor.requests,
        "responses": interceptor.responses,
    }