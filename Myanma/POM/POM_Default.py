from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#--------------------------------------------------------------------------------------#
class DMS_Login:
    def __init__(self, driver):
        self.driver = driver
        # self.username_input = (By.ID, "username")
        # self.password_input = (By.ID, "password")
        self.username_input = (By.XPATH, "//p[normalize-space(.)='Username']/following::input[1]")
        self.password_input = (By.XPATH, "//p[normalize-space(.)='Password']/following::input[1]")
        self.login_button = (By.XPATH, "//button[normalize-space()='Login']")

    def get_welcome_msg(self, username):
        return (By.XPATH, f"//h2[contains(., 'Welcome') and contains(., '{username}')]")

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        # Chờ username input xuất hiện
        user_input = WebDriverWait(self.driver, 5).until(
            EC.presence_of_element_located(self.username_input)
        )
        user_input.send_keys(username)

        pwd_input = WebDriverWait(self.driver, 3).until(
            EC.presence_of_element_located(self.password_input)
        )
        pwd_input.send_keys(password)

        WebDriverWait(self.driver, 3).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()


    def is_login_successful(self, username, timeout=10):
        welcome_locator = self.get_welcome_msg(username)
        print(welcome_locator)
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(welcome_locator)
            )
            return element.is_displayed()
        except:
            print("False")  # debug: Lỗi thì in False
            return False