import datetime
import random
import string
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from Utils.Master_Define import Master_Define

#--------------------------------------------------------------------------------------#
class DMS_Organization_Hierarchy:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.extension = Master_Define(driver)
        # Menu cha Organization Management
        self.menu_OrgManagement = (By.XPATH, "//a[p[normalize-space(text())='Organization Management']]")
        # Menu tab Organization Hierarchy
        self.tab_OrgHierarchy = (By.XPATH, "//p[normalize-space(text())='Organization Hierarchy']")
        # Button tạo mới Org Hierarchy
        self.button_CreateOrgHierarchy = (By.XPATH, "//*[contains(normalize-space(text()), 'Create')]")
        # Input thông tin tạo mới Org Hierarchy
        self.input_Channel = (By.XPATH, "//input[@name='channel']")
        self.input_NoOfLayers = (By.XPATH, "//input[@name='layer']")
        self.input_HierarchyName = (By.XPATH, "//input[@name='name']")
        self.input_EffectiveDate = (By.XPATH, "//input[@name='effectiveDate']")
            # Table rows
        self.input_HierarchyTableRows = (By.CSS_SELECTOR, "table[aria-label='simple table'] tbody tr")
        # Buttons
        self.button_Save = (By.XPATH, "//button[@type='button' and normalize-space()='Save']")
        self.button_Confirm = (By.XPATH, "//button[.//p[normalize-space()='Confirm']]")

    def click_Organization_Management(self):
        element = self.wait.until(EC.element_to_be_clickable(self.menu_OrgManagement))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        ActionChains(self.driver).move_to_element(element).perform()
        self.driver.execute_script("arguments[0].click();", element)

    def click_Organization_Hierarchy(self):
        hierarchy_tab = self.wait.until(EC.element_to_be_clickable(self.tab_OrgHierarchy))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", hierarchy_tab)
        self.driver.execute_script("arguments[0].click();", hierarchy_tab)

    def click_button_Create_OrgHierarchy(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_CreateOrgHierarchy))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add New Organization Hierarchy')]")
            )
        )

    def click_button_Save(self):
        save_btn = self.wait.until(EC.element_to_be_clickable(self.button_Save))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
        save_btn.click()
        print("Đã click button Save")

    def click_button_Confirm(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(self.button_Confirm))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
        confirm_btn.click()
        print("Đã click button Confirm")

    # Điều khiển random
    def input_info_Create_OrgHierarchy(self):
        # --- Chọn Channel ---
        channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
        print("Giá trị Channel được chọn:", channel_value)
        # --- HierarchyName ---
        hierarchy_name = "Orghierarchy_AT_" + self.extension.Random_Value_String(8)
        hierarchy_input = self.wait.until(EC.element_to_be_clickable(self.input_HierarchyName))
        hierarchy_input.send_keys(hierarchy_name)
        print("Giá trị HierarchyName được chọn:", hierarchy_name)
        # --- EffectiveDate ---
        today = datetime.date.today()
        effective_date = today.strftime("%d/%m/%Y")
        date_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
        date_input.clear()
        date_input.send_keys(effective_date)
        print("Giá trị Effective Date được chọn:", effective_date)
        # --- Layers ---
        while True:
            Layer_value = self.extension.Random_Value_With_Type_AriaControls(self.input_NoOfLayers)
            check = int(Layer_value.split()[0])
            if check < 5:
                break
        print("Giá trị Layers được chọn:", Layer_value)
        # --- Org Types theo số Layer ---
        num_layers = int(Layer_value.split()[0])
        print("Giá trị Layers tiếp tục:", num_layers)
        # Lấy tất cả các dòng table
        rows = self.wait.until(lambda d: len(d.find_elements(*self.input_HierarchyTableRows)) == num_layers)
        rows = self.driver.find_elements(*self.input_HierarchyTableRows)
        print("Số dòng table:", len(rows))
        array = []
        for i, row in enumerate(rows):
            # Lấy input Org Type trong dòng
            org_type_input = row.find_element(By.XPATH, ".//input[@placeholder='Select an item']")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", org_type_input)
            org_type_input.click()
            # Lấy id dropdown liên quan từ aria-controls
            menu_id = org_type_input.get_attribute("aria-controls")
            # Chờ và lấy tất cả option trong dropdown
            options = self.wait.until(
                EC.presence_of_all_elements_located((By.XPATH, f"//ul[@id='{menu_id}']/li"))
            )
            while True:
                chosen_option = random.choice(options)
                chosen_text = chosen_option.text
                if chosen_text not in array:
                    array.append(chosen_text)
                    chosen_option.click()
                    print(f"Chọn Org Type cho dòng {i+1}: {chosen_text}")
                    break

    # Điều khiển tạo bởi giá trị của con người
    def input_info_Create_OrgHierarchy_Control(self, channel_value, Layer_value, list_array):
        # --- Chọn Channel ---
        channel_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_Channel, channel_value)
        print("Giá trị Channel được chọn:", channel_value)
        # --- HierarchyName ---
        hierarchy_name = "Orghierarchy_AT_" + self.extension.Random_Value_String(8)
        hierarchy_input = self.wait.until(EC.element_to_be_clickable(self.input_HierarchyName))
        hierarchy_input.send_keys(hierarchy_name)
        print("Giá trị HierarchyName được chọn:", hierarchy_name)
        # --- EffectiveDate ---
        today = datetime.date.today()
        effective_date = today.strftime("%d/%m/%Y")
        date_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
        date_input.clear()
        date_input.send_keys(effective_date)
        print("Giá trị Effective Date được chọn:", effective_date)
        # --- Layers ---
        Layer_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_NoOfLayers, Layer_value)
        print("Giá trị Layers được chọn:", Layer_value)
        # --- Org Types theo số Layer ---
        num_layers = int(Layer_value.split()[0])
        print("Giá trị Layers tiếp tục:", num_layers)
        # Lấy tất cả các dòng table
        rows = self.wait.until(lambda d: len(d.find_elements(*self.input_HierarchyTableRows)) == num_layers)
        rows = self.driver.find_elements(*self.input_HierarchyTableRows)
        print("Số dòng table:", len(rows))
        
        for i, row in enumerate(rows):
            expected_value = list_array[i]
            # Lấy input Org Type trong dòng
            org_type_input = row.find_element(By.XPATH, ".//input[@placeholder='Select an item']")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", org_type_input)
            org_type_input.click()
            # Lấy id dropdown liên quan từ aria-controls
            menu_id = org_type_input.get_attribute("aria-controls")
            # Chờ và lấy tất cả option trong dropdown
            options = self.wait.until(
                EC.presence_of_all_elements_located((By.XPATH, f"//ul[@id='{menu_id}']/li"))
            )
            # Tìm option khớp với expected_value
            matched = False
            for option in options:
                if option.text.strip() == expected_value:
                    option.click()
                    print(f"=>>Chọn Org Type cho dòng {i+1}: {expected_value}")
                    matched = True
                    break
            if not matched:
                raise Exception(f"!---Không tìm thấy giá trị '{expected_value}' trong dropdown dòng {i+1}---!")

        return hierarchy_name
#--------------------------------------------------------------------------------------#
class DMS_Partner:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.extension = Master_Define(driver)
        # Menu tab Partner Management
        self.tab_Partner = (By.XPATH, "//p[normalize-space(text())='Partner Management']")
        # Button tạo mới Partner
        self.button_CreatePartner = (By.XPATH, "//*[contains(normalize-space(text()), 'Create')]")
        # Input thông tin để tạo mới Partner
        self.input_Channel = (By.XPATH, "//input[@name='channel']")
        self.input_PartnerName = (By.XPATH, "//input[@name='name']")
        self.input_Partner = (By.XPATH, "//input[@name='structure']")
        self.input_SaleModel = (By.XPATH, "//input[@name='saleModels']")
        self.clear_btn_SaleModel = (By.XPATH, "//input[@name='saleModels']/ancestor::div[contains(@class,'MuiAutocomplete-root')]//button[@aria-label='Xóa']")
        self.input_HierarchyName = (By.XPATH, "//div[contains(@class,'async-dropdown__control')]")
        # Buttons
        self.button_Save = (By.XPATH, "//button[@type='button' and normalize-space()='Save']")
        self.button_Confirm = (By.XPATH, "//button[.//p[normalize-space()='Confirm']]")

    def click_Partner_Management(self):
        partner_tab = self.wait.until(EC.element_to_be_clickable(self.tab_Partner))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", partner_tab)
        self.driver.execute_script("arguments[0].click();", partner_tab)

    def click_button_Create_Partner(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_CreatePartner))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add New Partner Management')]")
            )
        )
    def click_button_Save(self):
        save_btn = self.wait.until(EC.element_to_be_clickable(self.button_Save))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
        save_btn.click()
        print("Đã click button Save")

    def click_button_Confirm(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(self.button_Confirm))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
        confirm_btn.click()
        print("Đã click button Confirm")

    def input_info_Create_Partner(self):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- PartnerName ---
            partner_name = "Partner_AT_" + self.extension.Random_Value_String(8)
            partner_input = self.wait.until(EC.element_to_be_clickable(self.input_PartnerName))
            partner_input.clear()
            partner_input.send_keys(partner_name)
            print("Giá trị Partner Name được chọn:", partner_name)
            # --- Chọn Inhouse/Partner ---
            inhouse_partner_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Partner)
            print("Giá trị Inhouse/Partner được chọn:", inhouse_partner_value)
            # --- Chọn Sale Model ---
            salemodel_input = self.wait.until(EC.element_to_be_clickable(self.input_SaleModel))
            # Hover để nút Xóa hiện ra
            ActionChains(self.driver).move_to_element(salemodel_input).perform()
            clear_btn = self.wait.until(EC.element_to_be_clickable(self.clear_btn_SaleModel))
            clear_btn.click()
            salemodel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_SaleModel)
            print("Giá trị Sale Model được chọn:", salemodel_value)
            # --- Chọn Hierarchy Name ---
            hierarchy_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_HierarchyName)
            print("Giá trị Hierarchy Name được chọn:", hierarchy_value)
            # --- Điều kiện thoát vòng lặp ---
            if hierarchy_value is not None:
                break
        
        return partner_name

    def input_info_Create_Partner_Control(self, channel_value, hierarchy_value):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_Channel, channel_value)
            print("Giá trị Channel được chọn:", channel_value)
            # --- PartnerName ---
            partner_name = "Partner_AT_" + self.extension.Random_Value_String(8)
            partner_input = self.wait.until(EC.element_to_be_clickable(self.input_PartnerName))
            partner_input.clear()
            partner_input.send_keys(partner_name)
            print("Giá trị Partner Name được chọn:", partner_name)
            # --- Chọn Inhouse/Partner ---
            inhouse_partner_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Partner)
            print("Giá trị Inhouse/Partner được chọn:", inhouse_partner_value)
            # --- Chọn Sale Model ---
            salemodel_input = self.wait.until(EC.element_to_be_clickable(self.input_SaleModel))
            # Hover để nút Xóa hiện ra
            ActionChains(self.driver).move_to_element(salemodel_input).perform()
            clear_btn = self.wait.until(EC.element_to_be_clickable(self.clear_btn_SaleModel))
            clear_btn.click()
            salemodel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_SaleModel)
            print("Giá trị Sale Model được chọn:", salemodel_value)
            # --- Chọn Hierarchy Name ---
            hierarchy_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu_Control(self.input_HierarchyName, hierarchy_value)
            print("Giá trị Hierarchy Name được chọn:", hierarchy_value)
            # --- Điều kiện thoát vòng lặp ---
            if hierarchy_value is not None:
                break

#--------------------------------------------------------------------------------------#
class DMS_Organization_List:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.extension = Master_Define(driver)
        # Menu tab Organization Management
        self.tab_OrgList = (By.XPATH, "//p[normalize-space(text())='Organization List']")
        # Button tạo mới Org List
        self.button_CreateOrg = (By.XPATH, "//*[contains(normalize-space(text()), 'Create')]")
        # Input thông tin để tạo mới Organization
        self.input_Channel = (By.XPATH, "//input[@name='channel']")
        self.input_OrgName = (By.XPATH, "//input[@name='name']")
        self.input_EffectiveDate = (By.XPATH, "//input[@name='effectiveDate']")
        self.input_ParentPartner = (By.XPATH, "//p[normalize-space()='Parent']/following::input[@placeholder='Select an item'][1]")
        # Buttons
        self.button_Save = (By.XPATH, "//button[@type='button' and normalize-space()='Save']")
        self.button_Confirm = (By.XPATH, "//button[.//p[normalize-space()='Confirm']]")
    
    def click_Org_List(self):
        tab_OrgList = self.wait.until(EC.element_to_be_clickable(self.tab_OrgList))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", tab_OrgList)
        self.driver.execute_script("arguments[0].click();", tab_OrgList)

    def click_button_Create_Org(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_CreateOrg))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add New Organization List')]")
            )
        )

    def click_button_Save(self):
        save_btn = self.wait.until(EC.element_to_be_clickable(self.button_Save))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
        save_btn.click()
        print("Đã click button Save")

    def click_button_Confirm(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(self.button_Confirm))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
        confirm_btn.click()
        print("Đã click button Confirm")

    def input_info_Create_Organization(self):
        max_retry = 7
        retry_count = 0
        while True:
            retry_count += 1
            # --- Nếu quá số lần retry thì thoát luôn ---
            if retry_count > max_retry:
                print("!---Vượt quá số lần thử cho phép → thoát vòng lặp.")
                break
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Organization Name ---
            org_name = "Org_AT_" + self.extension.Random_Value_String(8)
            org_name_input = self.wait.until(EC.element_to_be_clickable(self.input_OrgName))
            org_name_input.clear()
            org_name_input.send_keys(org_name)
            print("Giá trị Org Name được chọn:", org_name)
            # --- EffectiveDate ---
            today = datetime.date.today()
            effective_date = today.strftime("%d/%m/%Y")
            date_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            date_input.clear()
            date_input.send_keys(effective_date)
            print("Giá trị Effective Date được chọn:", effective_date)
            #--- Parent Partner ---
            parent_input = self.wait.until(EC.element_to_be_clickable(self.input_ParentPartner))
            parent_input.click()
            # Click expand hết để có thể random vào giá trị con nếu có
            try:
                expand_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//p[normalize-space()='Expand']"))
                )
                expand_btn.click()
            except TimeoutException:
                print("!---Không tìm thấy nút Expand → reset Channel và chọn lại---!")   
                continue  # quay lại vòng while, chọn lại từ đầu
            # Lấy giá trị
            try:
                options = self.wait.until(
                    EC.presence_of_all_elements_located(
                        (By.XPATH, "//ul[@role='tree']//li[@role='treeitem']")
                    )
                )
            except TimeoutException:
                print("!---Không load được danh sách tree-item → reset Channel và chọn lại---!")
            # Lấy leaf nodes (không có ul con)
            leaf_nodes = [node for node in options if len(node.find_elements(By.XPATH, ".//ul")) == 0]
            # Lấy non-leaf nodes (có ít nhất 1 ul con)
            non_leaf_nodes = [node for node in options if len(node.find_elements(By.XPATH, ".//ul")) > 0]
            # Chọn node ngẫu nhiên dựa trên xác suất 50/50
            if random.random() < 0.4 and leaf_nodes:
                selected_node = random.choice(leaf_nodes)
            elif non_leaf_nodes:
                selected_node = random.choice(non_leaf_nodes)
            else:
                # Fallback nếu danh sách rỗng
                selected_node = random.choice(options)
            # Click vào div chứa label
            label_div = selected_node.find_element(By.CSS_SELECTOR, "div.MuiTreeItem-content")
            print("Random node:", label_div.text)
            label_div.click()
            # Nếu chọn phải leaf node → phải nhập Office Code + Office Name
            try:
                # Office Code dropdown
                office_code_dropdown = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//div[@id='officeCode']//div[contains(@class,'async-dropdown__control')]"))
                )
                office_code_dropdown.click()
                # Tìm input bên trong control
                office_code_input = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//div[@id='officeCode']//input[contains(@class,'async-dropdown__input')]"))
                )
                office_code_value = "Office_Code_" + self.extension.Random_Value_String(8)
                office_code_input.clear()
                office_code_input.send_keys(office_code_value)
                print("Office Code được chọn:", office_code_value)
                # Office Name (text input)
                office_name_input = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//input[@name='officeName']"))
                )
                office_name_input.click()
                office_name_value = "Office_" + ''.join(random.choices(string.ascii_uppercase, k=4))
                office_name_input.send_keys(office_name_value)
                print("Office Name đã nhập:", office_name_value)
            except TimeoutException:
                print("Không thấy field Office Code/Name")
            # --- Điều kiện thoát vòng lặp ---
            if label_div:
                print("Giá trị label_div:",label_div)
                break
            else:
                print("Lặp vòng mới")
                continue
    
    def input_info_Create_Organization_Control(self, channel_value):
        max_retry = 7
        retry_count = 0
        while True:
            retry_count += 1
            # --- Nếu quá số lần retry thì thoát luôn ---
            if retry_count > max_retry:
                print("!---Vượt quá số lần thử cho phép → thoát vòng lặp.")
                break
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_Channel, channel_value)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Organization Name ---
            org_name = "Org_AT_" + self.extension.Random_Value_String(8)
            org_name_input = self.wait.until(EC.element_to_be_clickable(self.input_OrgName))
            org_name_input.clear()
            org_name_input.send_keys(org_name)
            print("Giá trị Org Name được chọn:", org_name)
            # --- EffectiveDate ---
            today = datetime.date.today()
            effective_date = today.strftime("%d/%m/%Y")
            date_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            date_input.clear()
            date_input.send_keys(effective_date)
            print("Giá trị Effective Date được chọn:", effective_date)
            #--- Parent Partner ---
            parent_input = self.wait.until(EC.element_to_be_clickable(self.input_ParentPartner))
            parent_input.click()
            # Click expand hết để có thể random vào giá trị con nếu có
            try:
                expand_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//p[normalize-space()='Expand']"))
                )
                expand_btn.click()
                time.sleep(1)
            except TimeoutException:
                print("!---Không tìm thấy nút Expand → reset Channel và chọn lại---!")   
                continue  # quay lại vòng while, chọn lại từ đầu
            # Lấy giá trị
            try:
                options = self.wait.until(
                    EC.presence_of_all_elements_located(
                        (By.XPATH, "//ul[@role='tree']//li[@role='treeitem']")
                    )
                )
            except TimeoutException:
                print("!---Không load được danh sách tree-item → reset Channel và chọn lại---!")
            # Lấy leaf nodes (không có ul con)
            leaf_nodes = [node for node in options if len(node.find_elements(By.XPATH, ".//ul")) == 0]
            # Lấy non-leaf nodes (có ít nhất 1 ul con)
            non_leaf_nodes = [node for node in options if len(node.find_elements(By.XPATH, ".//ul")) > 0]
            # Chọn node ngẫu nhiên dựa trên xác suất 50/50
            if random.random() < 1 and leaf_nodes:
                selected_node = random.choice(leaf_nodes)
            elif non_leaf_nodes:
                selected_node = random.choice(non_leaf_nodes)
            else:
                # Fallback nếu danh sách rỗng
                selected_node = random.choice(options)
            # Click vào div chứa label
            label_div = selected_node.find_element(By.CSS_SELECTOR, "div.MuiTreeItem-content")
            print("Random node:", label_div.text)
            label_div.click()
            # Nếu chọn phải leaf node → phải nhập Office Code + Office Name
            try:
                # Office Code dropdown
                office_code_dropdown = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//div[@id='officeCode']//div[contains(@class,'async-dropdown__control')]"))
                )
                office_code_dropdown.click()
                # Tìm input bên trong control
                office_code_input = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//div[@id='officeCode']//input[contains(@class,'async-dropdown__input')]"))
                )
                office_code_value = "Office_Code_" + self.extension.Random_Value_String(8)
                office_code_input.clear()
                office_code_input.send_keys(office_code_value)
                print("Office Code được chọn:", office_code_value)
                # Office Name (text input)
                office_name_input = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//input[@name='officeName']"))
                )
                office_name_input.click()
                office_name_value = "Office_" + ''.join(random.choices(string.ascii_uppercase, k=4))
                office_name_input.send_keys(office_name_value)
                print("Office Name đã nhập:", office_name_value)
            except TimeoutException:
                print("Không thấy field Office Code/Name")
            # --- Điều kiện thoát vòng lặp ---
            if label_div:
                print("Giá trị label_div:",label_div)
                break
            else:
                print("Lặp vòng mới")
                continue