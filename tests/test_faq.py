import pytest
import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from locators import MainPageLocators
from test_data.faq_data import FAQ_TEST_DATA

class TestFAQ:
    @allure.feature("FAQ")
    @allure.story("Проверка вопросов и ответов в разделе FAQ")
    @pytest.mark.parametrize('question_index,expected_text_fragment', FAQ_TEST_DATA)
    def test_faq_questions(self, driver, question_index, expected_text_fragment):
        with allure.step("Инициализируем главную страницу"):
            main_page = MainPage(driver)
        
        with allure.step("Закрываем баннер куки"):
            main_page.close_cookie_banner()
        
            main_page.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_QUESTIONS))

        with allure.step(f"Нажимаем на вопрос с индексом {question_index}"):
            main_page.click_faq_question(question_index)
        
        with allure.step(f"Получаем текст ответа для вопроса {question_index}"):
            answer_text = main_page.get_faq_answer_text(question_index)
        
        with allure.step("Проверяем, что ответ содержит ожидаемый текст"):
            assert answer_text is not None, f"Ответ на вопрос {question_index} не найден"
            assert expected_text_fragment in answer_text, f"Ожидаемый текст '{expected_text_fragment}' не найден в ответе: '{answer_text}'"