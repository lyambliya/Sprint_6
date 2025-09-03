import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data.order_data import ORDER_TEST_DATA

class TestOrder:
    @allure.feature("Заказ самоката")
    @allure.story("Позитивный сценарий заказа самоката")
    @pytest.mark.parametrize('order_button_type,test_data', ORDER_TEST_DATA)
    def test_positive_order_flow(self, driver, order_button_type, test_data):
        with allure.step("Инициализируем главную страницу"):
            main_page = MainPage(driver)
        
        with allure.step("Закрываем баннер куки"):
            main_page.close_cookie_banner()
        
        with allure.step(f"Нажимаем кнопку 'Заказать' в {order_button_type}"):
            if order_button_type == 'header':
                main_page.click_order_button_header()
            else:
                main_page.click_order_button_footer()
        
        with allure.step("Инициализируем страницу заказа"):
            order_page = OrderPage(driver)
        
        with allure.step("Заполняем первую форму заказа"):
            assert order_page.fill_first_form(
                test_data['name'],
                test_data['lastname'],
                test_data['address'],
                test_data['metro_station'],
                test_data['phone']
            )
        
        with allure.step("Заполняем вторую форму заказа"):
            assert order_page.fill_second_form(
                test_data['date'],
                test_data['rental_period'],
                test_data['color_index'],
                test_data['comment']
            )
        
        with allure.step("Проверяем отображение модального окна подтверждения"):
            assert order_page.is_order_confirmation_displayed()

    @allure.feature("Навигация")
    @allure.story("Проверка редиректа по логотипу Самоката")
    def test_scooter_logo_redirect(self, driver):
        with allure.step("Инициализируем главную страницу"):
            main_page = MainPage(driver)
        
        with allure.step("Закрываем баннер куки"):
            main_page.close_cookie_banner()
        
        with allure.step("Нажимаем на логотип Самоката"):
            main_page.click_scooter_logo()
        
        with allure.step("Проверяем, что текущий URL содержит 'qa-scooter'"):
            assert "qa-scooter" in main_page.get_current_url()