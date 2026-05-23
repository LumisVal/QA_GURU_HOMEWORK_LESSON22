import allure
import pytest

from pages.search_page import SearchPage

@pytest.mark.platform("android")
@allure.title("Поиск статьи в Wikipedia")
def test_search_article():
    page = SearchPage()

    page.open_search()
    page.search_for("Appium")
    page.should_see_result("Appium")

@pytest.mark.platform("android")
@allure.title("Открытие найденной статьи")
def test_open_article_from_search():
    page = SearchPage()

    page.open_search()
    page.search_for("Appium")
    page.open_first_result()