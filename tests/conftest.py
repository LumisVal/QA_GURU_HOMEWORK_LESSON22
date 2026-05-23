import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from selene import browser

from config.settings import settings
from utils import attachments


def create_android_options():
    options = UiAutomator2Options()

    options.platform_name = "Android"
    options.platform_version = settings.android_os_version
    options.device_name = settings.android_device
    options.app = settings.android_app

    options.set_capability(
        "bstack:options",
        {
            "projectName": settings.project_name,
            "buildName": settings.build_name,
            "sessionName": settings.session_name,
        },
    )

    return options


def create_ios_options():
    options = XCUITestOptions()

    options.platform_name = "iOS"
    options.platform_version = settings.ios_os_version
    options.device_name = settings.ios_device
    options.app = settings.ios_app

    options.set_capability("autoAcceptAlerts", True)
    options.set_capability("newCommandTimeout", 300)

    options.set_capability(
        "bstack:options",
        {
            "projectName": settings.project_name,
            "buildName": settings.build_name,
            "sessionName": settings.session_name,
        },
    )

    return options


@pytest.fixture(scope="function", autouse=True)
def mobile_management(request):
    platform_marker = request.node.get_closest_marker("platform")

    if platform_marker:
        platform_name = platform_marker.args[0]
    else:
        platform_name = settings.platform_name

    if platform_name.lower() == "ios":
        options = create_ios_options()
    else:
        options = create_android_options()

    driver = webdriver.Remote(
        command_executor=(
            f"https://{settings.browserstack_user}:"
            f"{settings.browserstack_key}@hub.browserstack.com/wd/hub"
        ),
        options=options,
    )

    browser.config.driver = driver
    browser.config.timeout = 20

    yield

    attachments.add_screenshot(browser)
    attachments.add_page_source(browser)

    session_id = driver.session_id
    browser.quit()

    attachments.add_browserstack_video(session_id)