import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators import MainPageLocators

class MainPage(BasePage):
    @allure.step("Нажимаем кнопку 'Заказать' в header")
    def click_order_button_header(self):
        self.click(MainPageLocators.ORDER_BUTTON_HEADER)

    @allure.step("Нажимаем кнопку 'Заказать' в footer")
    def click_order_button_footer(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_FOOTER)
        self.click(MainPageLocators.ORDER_BUTTON_FOOTER)

    @allure.step("Прокручиваем к элементу")
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def click_faq_question(self, index):
        questions = self.wait.until(
            EC.visibility_of_all_elements_located(MainPageLocators.FAQ_QUESTIONS)
        )
        if index < len(questions):
            self.driver.execute_script("arguments[0].scrollIntoView();", questions[index])
            self.driver.execute_script("arguments[0].click();", questions[index])
            self.wait.until(EC.visibility_of_element_located((By.ID, f"accordion__panel-{index}")))

    @allure.step("Получаем текст ответа FAQ с индексом {index}")
    def get_faq_answer_text(self, index):
        try:
            answer_locator = (By.ID, f"accordion__panel-{index}")
            answer = self.wait.until(EC.visibility_of_element_located(answer_locator))
            return answer.text
        except:
            try:
                answers = self.wait.until(
                    EC.visibility_of_all_elements_located(MainPageLocators.FAQ_ANSWERS)
                )
                if index < len(answers) and answers[index].is_displayed():
                    return answers[index].text
            except:
                return None
        return None

    @allure.step("Нажимаем на логотип Самоката")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Получаем текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Закрываем баннер куки")
    def close_cookie_banner(self):
        try:
            cookie_button = self.driver.find_element(*MainPageLocators.COOKIE_BANNER)
            if cookie_button.is_displayed():
                cookie_button.click()
        except:
            pass