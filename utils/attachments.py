import allure
import requests

from config.settings import settings


def add_screenshot(browser):
    try:
        allure.attach(
            browser.driver.get_screenshot_as_png(),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        pass


def add_page_source(browser):
    try:
        allure.attach(
            browser.driver.page_source,
            name="page_source",
            attachment_type=allure.attachment_type.XML,
        )
    except Exception:
        pass


def add_browserstack_video(session_id):
    try:
        url = f"https://api.browserstack.com/app-automate/sessions/{session_id}.json"
        response = requests.get(
            url,
            auth=(settings.browserstack_user, settings.browserstack_key),
            timeout=10,
        )
        video_url = response.json()["automation_session"]["video_url"]

        allure.attach(
            video_url,
            name="BrowserStack video",
            attachment_type=allure.attachment_type.URI_LIST,
        )
    except Exception as error:
        allure.attach(
            str(error),
            name="BrowserStack video error",
            attachment_type=allure.attachment_type.TEXT,
        )