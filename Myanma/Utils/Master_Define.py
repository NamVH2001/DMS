import datetime
import random
import time
import string
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class Master_Define:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
# >>> Các Hàm xử lý logic đặc biệt <<<
    # Chọn random đối với dropdownlist dạng AriaControls
    def Random_Value_With_Type_AriaControls(self, field_locator):
        try:
            # Thử chờ và click vào field
            field_element = self.wait.until(EC.element_to_be_clickable(field_locator))
            field_element.click()
        except TimeoutException:
            print("!----Không thao tác được với field 1----")
            return True
        try:
            # Lấy menu id
            menu_id = field_element.get_attribute("aria-controls")
            # Lấy tất cả option
            options = WebDriverWait(self.driver, 3).until(
                EC.presence_of_all_elements_located((By.XPATH, f"//ul[@id='{menu_id}']/li"))
            )
            if not options:  # nếu list rỗng
                print(">>>Không có option nào trong dropdown<<<")
                return None
            # Random chọn 1 option
            option_element = random.choice(options)
            value = option_element.text
            option_element.click()
            return value
        except TimeoutException:
            print(f"!----Không thao tác được với field 2 để lấy option----")
            return None
        
    # Chọn random đối với dropdownlist dạng Async_Dropdown_Menu
    def Random_Value_With_Type_Async_Dropdown_Menu(self, field_locator):
        try:
            # Thử chờ và click vào field
            field_element = self.wait.until(EC.element_to_be_clickable(field_locator))
            field_element.click()
            # Locator cho options
            options_locator = (By.XPATH, "//div[contains(@class,'async-dropdown__menu')]//div[@role='option']")
            # Chờ tối đa 6s để menu hiển thị options
            options = WebDriverWait(self.driver, 3).until(
                EC.presence_of_all_elements_located(options_locator)
            )
            if not options:  # nếu list rỗng
                print(">>>Không có option nào trong dropdown<<<")
                return None
            # Random chọn 1 option
            option_element = random.choice(options)
            value = option_element.text.strip()
            option_element.click()
            return value
        except TimeoutException:
            print(f"!----Không thao tác được với field----")
            return None
    
    # Biến thể đối với dropdownlist dạng AriaControls được con người truyền vào (chọn đúng value, không random)
    def Random_Value_With_Type_AriaControls_Control(self, field_locator, value):
        try:
            # Thử chờ và click vào field
            field_element = self.wait.until(EC.element_to_be_clickable(field_locator))
            field_element.click()
        except TimeoutException:
            print("!----Không thao tác được với field----")
            return None
        try:
            # Lấy menu id
            menu_id = field_element.get_attribute("aria-controls")
            # Lấy tất cả option
            options = WebDriverWait(self.driver, 2).until(
                EC.presence_of_all_elements_located((By.XPATH, f"//ul[@id='{menu_id}']/li"))
            )
            if not options:  # nếu list rỗng
                print(">>>Không có option nào trong dropdown<<<")
                return None
            # Tìm option khớp với value
            matched = None
            for option in options:
                if option.text.strip() == value.strip():
                    matched = option
                    break
            if matched:
                matched.click()
                return value
            else:
                print(f"!---Không tìm thấy option có value = '{value}' trong dropdown---!")
                return None
        except TimeoutException:
            print("!----Không thao tác được với dropdown----")
            return None
        
    # Biến thể đối với dropdownlist dạng Async_Dropdown_Menu
    def Random_Value_With_Type_Async_Dropdown_Menu_Control(self, field_locator, value):
        try:
            # Thử chờ và click vào field
            field_element = self.wait.until(EC.element_to_be_clickable(field_locator))
            field_element.click()
            # Locator cho options
            options_locator = (By.XPATH, "//div[contains(@class,'async-dropdown__menu')]//div[@role='option']")
            # Chờ tối đa 6s để menu hiển thị options
            options = WebDriverWait(self.driver, 2).until(
                EC.presence_of_all_elements_located(options_locator)
            )
            if not options:  # nếu list rỗng
                print(">>>Không có option nào trong dropdown<<<")
                return None
            # Tìm option khớp với value
            matched = None
            for option in options:
                if option.text.strip() == value.strip():
                    matched = option
                    break
            if matched:
                matched.click()
                return value
            else:
                print(f"!---Không tìm thấy option có value = '{value}' trong dropdown---!")
                return None
        except TimeoutException:
            print("!----Không thao tác được với dropdown----")
            return None
        
    # Random 1 chuỗi gồm 8 ký tự
    def Random_Value_String(self, length=8):
        # Tạo chuỗi ngẫu nhiên
        letters = string.ascii_letters 
        return ''.join(random.choice(letters) for _ in range(length))
    
    # Random 1 dãy số gồm 10 ký tự
    def Random_Value_Number(self):
        # Random số ngẫu nhiên có 10 chữ số
        random_number = random.randint(10**9, 10**10 - 1)
        return str(random_number)
    
    # Random số bất kì từ 1 > 20
    def Random_number(self):
        return str(random.randint(1, 20))
    
    # Random ngày bằng hoặc nhỏ hơn ngày hiện tại
    def Random_Value_Date_Equal_Less_Today(self, max_days_ahead: int = 10) -> str:
        today = datetime.date.today()
        random_date = today - datetime.timedelta(days=random.randint(0, max_days_ahead))
        return random_date.strftime("%d/%m/%Y")

    # Random ngày nhỏ hơn ngày hiện tại
    def Random_Value_Date_Less_Today(self, min_age: int, max_age: int):
        today = datetime.date.today()
        # Khoảng thời gian hợp lệ cho ngày sinh
        latest_birthdate = today.replace(year=today.year - min_age)   
        earliest_birthdate = today.replace(year=today.year - max_age) 
        # Random ngày trong khoảng [earliest_birthdate, latest_birthdate]
        delta_days = (latest_birthdate - earliest_birthdate).days
        random_date = earliest_birthdate + datetime.timedelta(days=random.randint(0, delta_days))
        return random_date.strftime("%d/%m/%Y")

    # Thực hiện chọn lại Agent Type khi giá trị không tồn tại để chọn
    def input_Channel_AgentType(self, Channel, AgentType):
        while True:
            # --- Chọn Channel ---
            channel_value = self.Random_Value_With_Type_AriaControls(Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Thử chọn Agent Type (tối đa 2 lần click) ---
            for attempt in range(2):
                agent_type_value = self.Random_Value_With_Type_Async_Dropdown_Menu(AgentType)
                if agent_type_value:
                    print(f"Giá trị Agent Type được chọn (lần {attempt+1}):", agent_type_value)
                    return channel_value, agent_type_value
                else:
                    print(f">>> Lần {attempt+1}: chưa có Agent Type, thử click lại...")
                    field_element = self.wait.until(EC.element_to_be_clickable(AgentType))
                    field_element.click()
            # Nếu 2 lần đều không có thì thử Channel khác
            print(">>> Channel này chưa load được Agent Type, thử Channel khác...")

    # Kiểm tra xem field Organization có required không?
    def is_organization_required(self) -> int:
        options_locator = (
            By.XPATH,
            "//p[contains(normalize-space(text()), 'Organization')]/span[@class='label-required']"
        )
        try:
            WebDriverWait(self.driver, 6).until(
                EC.presence_of_element_located(options_locator)
            )
            return 1
        except TimeoutException:
            return 0
    
    # Hàm điều khiển kiểm tra Log lỗi
    @staticmethod
    def wait_for_message(driver, timeout=5):
        wait = WebDriverWait(driver, timeout)
        try:
            element = wait.until(
                lambda d: d.find_element(By.XPATH, "//*[contains(normalize-space(text()), 'Data is created successfully!')]") 
                        if len(d.find_elements(By.XPATH, "//*[contains(normalize-space(text()), 'Data is created successfully!')]")) > 0
                        else d.find_element(By.XPATH, "//div[contains(@class,'Toastify__toast-body') and @role='alert']")
            )
            # lấy cả text con
            return element.get_attribute("textContent").strip()
        except TimeoutException:
            return None
# >>> End - Các Hàm xử lý logic đặc biệt <<<