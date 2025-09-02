import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--window-size=1920,1080")  # Фиксированный размер окна
    
    # Включаем логирование
    chrome_options.set_capability('goog:loggingPrefs', {'browser': 'ALL'})
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    driver.get("https://qa-scooter.praktikum-services.ru/")
    
    yield driver
    
    # Сохраняем логи перед выходом
    try:
        logs = driver.get_log('browser')
        with open('browser_logs.txt', 'w', encoding='utf-8') as f:
            for log in logs:
                f.write(f"{log['level']}: {log['message']}\n")
    except:
        pass
    
    driver.quit()