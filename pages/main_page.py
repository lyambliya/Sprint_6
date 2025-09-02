from .base_page import BasePage
from .locators import MainPageLocators

class MainPage(BasePage):
    def click_order_button_header(self):
        self.click(MainPageLocators.ORDER_BUTTON_HEADER)
    
    def click_order_button_footer(self):
        self.click(MainPageLocators.ORDER_BUTTON_FOOTER)
    
    def click_faq_question(self, index):
        questions = self.driver.find_elements(*MainPageLocators.FAQ_QUESTIONS)
        if index < len(questions):
            self.driver.execute_script("arguments[0].click();", questions[index])
    
    def get_faq_answer_text(self, index):
        try:
            answers = self.driver.find_elements(*MainPageLocators.FAQ_ANSWERS)
            if index < len(answers) and answers[index].is_displayed():
                return answers[index].text
        except:
            return None
    
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)
    
    def get_current_url(self):
        return self.driver.current_url
    
    def close_cookie_banner(self):
        try:
            cookie_button = self.driver.find_element(*MainPageLocators.COOKIE_BANNER)
            if cookie_button.is_displayed():
                cookie_button.click()
        except:
            pass