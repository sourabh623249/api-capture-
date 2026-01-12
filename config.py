HEADLESS = True

PAGE_URL = "https://www.cholainsurance.com/car-insurance"

PAGE_TIMEOUT = 60000
WAIT_AFTER_SUBMIT = 15  # seconds

CHROMIUM_ARGS = [
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-gpu",
    "--disable-blink-features=AutomationControlled",
]

MOBILE_UA = (
    "Mozilla/5.0 (Linux; Android 13; Pixel 7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Mobile Safari/537.36"
)