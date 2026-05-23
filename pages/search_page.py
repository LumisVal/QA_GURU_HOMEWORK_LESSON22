import allure
from selene import browser, have


class SearchPage:

    @allure.step("Пропустить onboarding")
    def skip_onboarding(self):
        browser.element(
            ("id", "org.wikipedia.alpha:id/fragment_onboarding_skip_button")
        ).click()

    @allure.step("Закрыть попап")
    def close_popup(self):
        close_buttons = browser.driver.find_elements(
            "id",
            "org.wikipedia.alpha:id/closeButton"
        )

        if close_buttons:
            close_buttons[0].click()

    @allure.step("Открыть поиск")
    def open_search(self):
        self.skip_onboarding()
        self.close_popup()

        browser.element(
            ("id", "org.wikipedia.alpha:id/search_container")
        ).click()

    @allure.step("Ввести поисковый запрос")
    def search_for(self, text):
        browser.element(
            ("id", "org.wikipedia.alpha:id/search_src_text")
        ).type(text)

    @allure.step("Проверить результаты поиска")
    def should_see_result(self, text):
        browser.all(
            ("id", "org.wikipedia.alpha:id/page_list_item_title")
        ).first.should(have.text(text))

    @allure.step("Открыть первую статью")
    def open_first_result(self):
        browser.all(
            ("id", "org.wikipedia.alpha:id/page_list_item_title")
        ).first.click()