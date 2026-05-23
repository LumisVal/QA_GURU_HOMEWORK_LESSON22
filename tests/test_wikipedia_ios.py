import allure
from selene import browser, have
import pytest

@pytest.mark.platform("ios")
@allure.title("Check BrowserStack sample iOS app UI")
def test_ios_sample_app():
    browser.element(
        ("accessibility id", "Text Button")
    ).click()

    browser.element(
        ("accessibility id", "Text Input")
    ).should(
        have.attribute("value").value("Enter a text")
    )