from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import allure
from .base_page import BasePage
from locators import OrderPageLocators, MainPageLocators

class OrderPage(BasePage):
    @allure.step("Закрываем баннер куки")
    def close_cookie_banner(self):
        try:
            cookie_button = self.driver.find_element(*MainPageLocators.COOKIE_BANNER)
            if cookie_button.is_displayed():
                cookie_button.click()
        except:
            pass

    @allure.step("Заполняем первую форму заказа")
    def fill_first_form(self, name, lastname, address, metro_station, phone):
        self.close_cookie_banner()
        
        self.send_keys(OrderPageLocators.NAME_INPUT, name)
        self.send_keys(OrderPageLocators.LASTNAME_INPUT, lastname)
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)
        
        metro_input = self.driver.find_element(*OrderPageLocators.METRO_STATION_INPUT)
        metro_input.click()
        metro_input.send_keys(metro_station)
        
        metro_options = self.driver.find_elements(*OrderPageLocators.METRO_STATION_OPTION)
        if metro_options:
            metro_options[0].click()
        
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone)
        
        next_button = self.driver.find_element(*OrderPageLocators.NEXT_BUTTON)
        self.driver.execute_script("arguments[0].click();", next_button)
        
        return True

    @allure.step("Заполняем вторую форму заказа")
    def fill_second_form(self, date, rental_period, color_index, comment):
        date_input = self.driver.find_element(*OrderPageLocators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        self.driver.find_element(By.TAG_NAME, "body").click()
        
        period_dropdown = self.driver.find_element(*OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_dropdown.click()
        
        period_options = self.driver.find_elements(*OrderPageLocators.RENTAL_PERIOD_OPTION)
        if period_options and rental_period < len(period_options):
            period_options[rental_period].click()
        
        color_selectors = [OrderPageLocators.COLOR_BLACK, OrderPageLocators.COLOR_GREY]
        if color_index < len(color_selectors):
            color_checkbox = self.driver.find_element(*color_selectors[color_index])
            self.driver.execute_script("arguments[0].click();", color_checkbox)
        
        comment_input = self.driver.find_element(*OrderPageLocators.COMMENT_INPUT)
        comment_input.clear()
        comment_input.send_keys(comment)
        
        order_button = self.driver.find_element(*OrderPageLocators.ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", order_button)
        
        return True

    @allure.step("Проверяем отображение модального окна подтверждения заказа")
    def is_order_confirmation_displayed(self):
        try:
            confirm_modal = self.wait.until(
                EC.visibility_of_element_located(OrderPageLocators.CONFIRM_MODAL)
            )
            modal_text = confirm_modal.text
            return "Хотите оформить заказ" in modal_text
        except:
            return False