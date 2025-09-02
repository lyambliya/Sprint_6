import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.locators import MainPageLocators

class TestOrder:
    @pytest.mark.parametrize('order_button_type,test_data', [
        ('header', {
            'name': 'Иван',
            'lastname': 'Иванов',
            'address': 'ул. Пушкина, д. 10',
            'metro_station': 'Сокольники',
            'phone': '+79991234567',
            'date': '31.12.2024',
            'rental_period': 0,
            'color_index': 0,
            'comment': 'Тестовый заказ'
        }),
        ('footer', {
            'name': 'Петр',
            'lastname': 'Петров',
            'address': 'ул. Лермонтова, д. 5',
            'metro_station': 'Лубянка',
            'phone': '+79998765432',
            'date': '25.12.2024',
            'rental_period': 1,
            'color_index': 1,
            'comment': 'Второй тестовый заказ'
        })
    ])
    def test_positive_order_flow(self, driver, order_button_type, test_data):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        
        if order_button_type == 'header':
            main_page.click_order_button_header()
        else:
            footer_button = driver.find_element(*MainPageLocators.ORDER_BUTTON_FOOTER)
            driver.execute_script("arguments[0].scrollIntoView();", footer_button)
            main_page.click_order_button_footer()
        
        order_page = OrderPage(driver)
        
        assert order_page.fill_first_form(
            test_data['name'],
            test_data['lastname'],
            test_data['address'],
            test_data['metro_station'],
            test_data['phone']
        )
        
        assert order_page.fill_second_form(
            test_data['date'],
            test_data['rental_period'],
            test_data['color_index'],
            test_data['comment']
        )
        
        assert order_page.is_order_confirmation_displayed()
    
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_scooter_logo()
        assert "qa-scooter" in main_page.get_current_url()