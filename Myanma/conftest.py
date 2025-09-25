import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from POM.POM_Default import DMS_Login 

#--------------------------------------------------------------------------------------#
# Khởi tạo nhận driver, môi trường test Chorme
@pytest.fixture(scope="session")
def driver():
    # Tạo Chrome Options
    options = Options()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("--disable-logging")
    options.add_argument("--log-level=3")  # chỉ log critical
    # Khởi tạo Chrome trước mỗi testcase
    service = Service(ChromeDriverManager().install(),log_path=os.devnull)  # chặn cả stderr từ chromedriver
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    # Sau khi test kết thúc -> đóng trình duyệt
    driver.quit()

#Luôn login trước cho mỗi case khi bắt đầu test
@pytest.fixture(scope="session")
def logged_in_driver(driver):
    # Dùng POM login
    web_DMS = DMS_Login(driver)
    # web_DMS.open("https://frontend-ies-development.unit.vn/test-dms/login")
    web_DMS.open("http://192.168.1.137:3005")
    web_DMS.login("devops", "Xhdaf81@bd722#")  # account test
    return driver