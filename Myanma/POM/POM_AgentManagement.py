import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from Utils.Master_Define import Master_Define

#--------------------------------------------------------------------------------------#
class DMS_Agent_Hierarchy:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.extension = Master_Define(driver)
        # Menu cha Agent Management
        self.menu_AgentManagement = (By.XPATH, "//a[p[normalize-space(text())='Agent Management']]")
        # Menu tab Agent Hierarchy
        self.tab_AgentHierarchy = (By.XPATH, "//p[normalize-space(text())='Agent Hierarchy']")
        # Button tạo mới Agent Hierarchy
        self.button_CreateAgentHierarchy = (By.XPATH, "//*[contains(normalize-space(text()), 'Create')]")
        # Input thông tin để tạo mới Agent Hierarchy
        self.input_Channel = (By.XPATH, "//input[@name='channel']")
        self.input_AgentType = (By.XPATH, "//input[@name='agentType']")
        self.input_GroupType = (By.XPATH, "//input[@name='groupType']")
        self.input_Level = (By.XPATH, "//input[@name='typeLevel']")
        self.input_ManageOrg = (By.XPATH, "//input[@name='orgHierarchyTypeList']")
        self.input_RepotingTo = (By.XPATH, "//input[@name='reportingToList']")
        self.input_IntroduceFor = (By.XPATH, "//input[@name='introForList']")
        self.input_RecruitFor = (By.XPATH, "//input[@name='recruitForList']")
        self.input_Indirect = (By.XPATH, "//input[@name='motherForList']")
        self.input_MovementType = (By.XPATH, "//input[@name='listMovementConfig.0.movementType']")
        # Buttons
        self.button_Save = (By.XPATH, "//button[@type='button' and normalize-space()='Save']")
        self.button_Confirm = (By.XPATH, "//button[.//p[normalize-space()='Confirm']]")

    def click_Agent_Management(self):
        element = self.wait.until(EC.element_to_be_clickable(self.menu_AgentManagement))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        ActionChains(self.driver).move_to_element(element).perform()
        self.driver.execute_script("arguments[0].click();", element)

    def click_Agent_Hierarchy(self):
        hierarchy_tab = self.wait.until(EC.element_to_be_clickable(self.tab_AgentHierarchy))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", hierarchy_tab)
        self.driver.execute_script("arguments[0].click();", hierarchy_tab)

    def click_button_Create_AgentHierarchy(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_CreateAgentHierarchy))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add New Agent Hierarchy')]")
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

    def input_info_Create_AgentHierarchy(self):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Type ---
            agenttype_value = self.extension.Random_Value_With_Type_AriaControls(self.input_AgentType)
            print("Giá trị Agent Type được chọn:", agenttype_value)
            # --- Chọn Group Type ---
            grouptype_value = self.extension.Random_Value_With_Type_AriaControls(self.input_GroupType)
            print("Giá trị Group Type được chọn:", grouptype_value)
            # --- Chọn Level ---
            level_value = self.extension.Random_number()
            level_input = self.wait.until(EC.element_to_be_clickable(self.input_Level))
            level_input.clear()
            level_input.send_keys(level_value)
            print("Giá trị Level được chọn:", level_value)
            # --- Chọn Manage Organization ---
            if grouptype_value != 'Agency':
                manageorg = self.extension.Random_Value_With_Type_AriaControls(self.input_ManageOrg)
                print("Giá trị Manage Organization được chọn:", manageorg)
            else:
                reportto = self.extension.Random_Value_With_Type_AriaControls(self.input_RepotingTo)
                print("Giá trị Manage Reporting To được chọn:", reportto)
                introducefor = self.extension.Random_Value_With_Type_AriaControls(self.input_IntroduceFor)
                print("Giá trị Manage Introducer For được chọn:", introducefor)
                recruitfor = self.extension.Random_Value_With_Type_AriaControls(self.input_RecruitFor)
                print("Giá trị Manage Recruiter For được chọn:", recruitfor)
                indirect = self.extension.Random_Value_With_Type_AriaControls(self.input_Indirect)
                print("Giá trị Manage Indirect Leader được chọn:", indirect)
            # --- Chọn Movement Type ---
            movetype = self.extension.Random_Value_With_Type_AriaControls(self.input_MovementType)
            print("Giá trị Movement Type được chọn:", movetype)
            if agenttype_value is not None:
                break

    def input_info_Create_AgentHierarchy_Control(self, channel, agent_type, group_type, level, movement_type):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_Channel, channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Type ---
            agenttype_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_AgentType, agent_type)
            print("Giá trị Agent Type được chọn:", agenttype_value)
            # --- Chọn Group Type ---
            grouptype_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_GroupType, group_type)
            print("Giá trị Group Type được chọn:", grouptype_value)
            # --- Chọn Level ---
            level_value = level
            level_input = self.wait.until(EC.element_to_be_clickable(self.input_Level))
            level_input.clear()
            level_input.send_keys(level_value)
            print("Giá trị Level được chọn:", level_value)
            # --- Chọn Manage Organization ---
            if grouptype_value != 'Agency':
                manageorg = self.extension.Random_Value_With_Type_AriaControls(self.input_ManageOrg)
                print("Giá trị Manage Organization được chọn:", manageorg)
            else:
                reportto = self.extension.Random_Value_With_Type_AriaControls(self.input_RepotingTo)
                print("Giá trị Manage Reporting To được chọn:", reportto)
                introducefor = self.extension.Random_Value_With_Type_AriaControls(self.input_IntroduceFor)
                print("Giá trị Manage Introducer For được chọn:", introducefor)
                recruitfor = self.extension.Random_Value_With_Type_AriaControls(self.input_RecruitFor)
                print("Giá trị Manage Recruiter For được chọn:", recruitfor)
                indirect = self.extension.Random_Value_With_Type_AriaControls(self.input_Indirect)
                print("Giá trị Manage Indirect Leader được chọn:", indirect)
            # --- Chọn Movement Type ---
            movetype = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_MovementType, movement_type)
            print("Giá trị Movement Type được chọn:", movetype)
            if agenttype_value is not None:
                break

    