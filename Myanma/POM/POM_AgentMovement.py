import datetime
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from Utils.Master_Define import Master_Define

#--------------------------------------------------------------------------------------#
class DMS_Agent_Movement:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 6)
        self.extension = Master_Define(driver)
        # Menu cha Agent Movement
        self.menu_AgentMovement = (By.XPATH, "//a[p[normalize-space(text())='Agent Movement']]")
        # Button tạo mới Case-by-case Movement
        self.button_Create = (By.XPATH, "//*[contains(normalize-space(text()), 'Create')]")
        self.button_AddAppoint = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Appointment')]")
        self.button_AddPromote = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Promotion')]")
        self.button_AddDemote = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Demotion')]")
        self.button_AddTer = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Termination')]")
        self.button_AddRein = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Reinstatement')]")
        self.button_AddTransfer = (By.XPATH, "//*[contains(normalize-space(text()), 'Add Transfer')]")
        # Input thông tin để tạo mới
        self.input_Channel = (By.XPATH, "//input[@name='channel']")
        self.input_AgentCode = (By.XPATH, "//*[normalize-space(text())='Agent Code']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_AgentType = (By.XPATH, "//*[normalize-space(text())='Agent Type']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_FirstName = (By.XPATH, "//input[@name='firstName']")
        self.input_LastName = (By.XPATH, "//input[@name='lastName']")
        self.input_IDNumber = (By.XPATH, "//input[@name='idNumber']")
        self.input_DateOfIssue = (By.XPATH, "//input[@name='idNumberIssuedDate']")
        self.input_PlaceOfIssue = (By.XPATH, "//input[@name='idNumberIssuedPlace']")
        self.input_Gender = (By.XPATH, "//input[@name='gender']")
        self.input_DateOfBirth = (By.XPATH, "//input[@name='dob']")
        self.input_PlaceOfBirth = (By.XPATH, "//input[@name='pob']")
        self.input_MaritalStatus = (By.XPATH, "//input[@name='maritalStatus']")
        self.input_PhoneNumber = (By.XPATH, "//input[@id='phoneNumber']")
        self.input_Email = (By.XPATH, "//input[@name='email']")
        self.input_Education = (By.XPATH, "//input[@name='education']")
        self.input_Career = (By.XPATH, "//input[@name='career']")
        self.input_ProvinceCity = (By.XPATH, "//*[normalize-space(text())='Province/City']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_District = (By.XPATH, "//*[normalize-space(text())='District']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_Ward = (By.XPATH, "//*[normalize-space(text())='Ward']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_Address = (By.XPATH, "//input[@name='permanentAddress']")
        self.input_Checkbox_CopyAddress = (By.XPATH, "//label[.//span[text()='Is the same as Permanent Address']]")
        self.input_Introducer = (By.XPATH, "//*[normalize-space(text())='Introducer']/following::div[contains(@class,'async-dropdown__control')][1]")
        self.input_IntroducerID = (By.XPATH, "//input[@name='introIdNumber']")
        self.input_MofNo = (By.XPATH, "//input[@name='mofNo']")
        self.input_MofDate = (By.XPATH, "//input[@name='mofDate']")
        self.input_EffectiveDate = (By.XPATH, "//input[@name='effectiveDate']")
        self.input_ReasonCode = (By.XPATH, "//input[@name='reasonCode']")
        self.input_AgentTypeAfterPromote = (By.XPATH, "//input[@name='agentTypeAfter']")
        self.input_Reason = (By.XPATH, "//input[@name='reason']")
        self.input_AgentTypeAfterDemote = (By.XPATH, "//input[@name='newAgentType']")
        self.input_NewReportingTo = (By.XPATH, "//input[@name='reportingToAfter']")
        self.input_NewOrg = (By.XPATH, "//input[@name='organizationAfter']")
        self.input_NewOrgDemote = (By.XPATH, "//input[@name='newOrganization']")
        self.oldreporting = (By.XPATH, "//p[normalize-space()='Before']/following::input[@name='reportingToBefore'][1]")
        # Buttons
        self.button_Submit = (By.XPATH, "//button[@type='button' and normalize-space()='Submit']")
        self.button_Save = (By.XPATH, "//button[@type='button' and normalize-space()='Save']")
        self.button_Confirm = (By.XPATH, "//button[.//p[normalize-space()='Confirm']]")

    def click_Agent_Movement(self):
        element = self.wait.until(EC.element_to_be_clickable(self.menu_AgentMovement))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        ActionChains(self.driver).move_to_element(element).perform()
        self.driver.execute_script("arguments[0].click();", element)

    def click_button_Create(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_Create))
        self.driver.execute_script("arguments[0].click();", create_btn)
    
    def click_button_AddAppoint(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddAppoint))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Appointment')]")
            )
        )

    def click_button_AddPromote(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddPromote))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Promotion')]")
            )
        )

    def click_button_AddDemote(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddDemote))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Demotion')]")
            )
        )

    def click_button_AddTer(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddTer))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Termination')]")
            )
        )

    def click_button_AddRein(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddRein))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Reinstatement')]")
            )
        )

    def click_button_AddTransfer(self):
        create_btn = self.wait.until(EC.visibility_of_element_located(self.button_AddTransfer))
        self.driver.execute_script("arguments[0].click();", create_btn)
        # Chờ form/popup Add New mở ra
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(normalize-space(text()), 'Add Transfer')]")
            )
        )

    def click_button_Submit(self):
        save_btn = self.wait.until(EC.element_to_be_clickable(self.button_Submit))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
        save_btn.click()
        print("Đã click button Submit")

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

# >>> Xử lý nhập tin để tạo mới <<<
    # --- Appointment ---
    def input_info_AddAppoint(self):
        # --- Nhập Channel + AgentType ---
        self.extension.input_Channel_AgentType(self.input_Channel, self.input_AgentType)
        # --- Nhập First + Last Name ---
        firstname_value = self.extension.Random_Value_String(8)
        firstname_input = self.wait.until(EC.element_to_be_clickable(self.input_FirstName))
        firstname_input.send_keys(firstname_value)
        print("Giá trị First Name được chọn:", firstname_value)
        lastname_value = self.extension.Random_Value_String(8)
        lastname_input = self.wait.until(EC.element_to_be_clickable(self.input_LastName))
        lastname_input.send_keys(lastname_value)
        print("Giá trị Last Name được chọn:", lastname_value)
        # --- Nhập ID Number + Date Of Issue + Place Of Issue ---
        idnumber_value = self.extension.Random_Value_String(8)
        idnumber_input = self.wait.until(EC.element_to_be_clickable(self.input_IDNumber))
        idnumber_input.send_keys(idnumber_value)
        print("Giá trị ID Number được chọn:", idnumber_value)
        dos_value = self.extension.Random_Value_Date_Equal_Less_Today(15)
        dos_input = self.wait.until(EC.element_to_be_clickable(self.input_DateOfIssue))
        dos_input.clear()
        dos_input.send_keys(dos_value)
        print("Giá trị Date of issue được chọn:", dos_value)
        pos_value = self.extension.Random_Value_With_Type_AriaControls(self.input_PlaceOfIssue)
        print("Giá trị Place of issue được chọn:", pos_value)
        # --- Nhập Gender + Date Of Birth + Place Of Birth ---
        gender_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Gender)
        print("Giá trị Gender được chọn:", gender_value)
        dob_value = self.extension.Random_Value_Date_Less_Today(18,60)
        dob_input = self.wait.until(EC.element_to_be_clickable(self.input_DateOfBirth))
        dob_input.clear()
        dob_input.send_keys(dob_value)
        print("Giá trị Date of birth được chọn:", dob_value)
        pob_value = "Tỉnh"+self.extension.Random_Value_String(8)
        pob_input = self.wait.until(EC.element_to_be_clickable(self.input_PlaceOfBirth))
        pob_input.send_keys(pob_value)
        print("Giá trị Place of birth được chọn:", pob_value)
        # --- Nhập Marital Status + Phone number + Email + Education + Career ---
        marital_status_value = self.extension.Random_Value_With_Type_AriaControls(self.input_MaritalStatus)
        print("Giá trị Marital Status được chọn:", marital_status_value)
        phonenumber_value = self.extension.Random_Value_Number()
        phonenumber_input = self.wait.until(EC.element_to_be_clickable(self.input_PhoneNumber))
        phonenumber_input.send_keys(phonenumber_value)
        print("Giá trị Phone Number được chọn:", phonenumber_value)
        email_value = self.extension.Random_Value_String(8)+"@gmail.com"
        email_input = self.wait.until(EC.element_to_be_clickable(self.input_Email))
        email_input.send_keys(email_value)
        print("Giá trị Email được chọn:", email_value)
        education_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Education)
        print("Giá trị Education được chọn:", education_value)
        career_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Career)
        print("Giá trị Career được chọn:", career_value)
        # --- Nhập Province/City + District + Ward + Address ---
        city_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_ProvinceCity)
        print("Giá trị Province/City được chọn:", city_value)
        district_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_District)
        print("Giá trị District được chọn:", district_value)
        ward_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_Ward)
        print("Giá trị Ward được chọn:", ward_value)
        address_value = self.extension.Random_Value_String(8)
        address_input = self.wait.until(EC.element_to_be_clickable(self.input_Address))
        address_input.send_keys(address_value)
        print("Giá trị Address được chọn:", address_value)
        # --- Click Checkbox để sao chép giá trị ---
        Checkbox = self.wait.until(EC.element_to_be_clickable(self.input_Checkbox_CopyAddress))
        Checkbox.click()
        # --- Nhập Introducer + Introduce ID Number + MOF No + MOF Date ---
        introducer_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_Introducer)
        print("Giá trị Introducer được chọn:", introducer_value)
        introduce_id_value = self.extension.Random_Value_Number()
        introduce_id_input = self.wait.until(EC.element_to_be_clickable(self.input_IntroducerID))
        introduce_id_input.send_keys(introduce_id_value)
        print("Giá trị Introduce ID Number được chọn:", introduce_id_value)
        mofno_value = self.extension.Random_Value_Number()
        mofno_input = self.wait.until(EC.element_to_be_clickable(self.input_MofNo))
        mofno_input.send_keys(mofno_value)
        print("Giá trị MOF No được chọn:", mofno_value)
        mofdate_value = self.extension.Random_Value_Date_Equal_Less_Today(15)
        mofdate_input = self.wait.until(EC.element_to_be_clickable(self.input_MofDate))
        mofdate_input.clear()
        mofdate_input.send_keys(mofdate_value)
        print("Giá trị MOF Date được chọn:", mofdate_value)
    # --- End Appoint ---

    # --- Promotion ---
    def input_info_AddPromote(self):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Code ---
            agent_code_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_AgentCode)
            print("Giá trị Agent Code được chọn:", agent_code_value)
            if agent_code_value is None or "CAO" in agent_code_value:
                continue
            # --- Chọn Effective Date ---
            effective_value = datetime.date.today().strftime("%d/%m/%Y")
            effective_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            effective_input.clear()
            effective_input.send_keys(effective_value)
            print("Giá trị Effective Date được chọn:", effective_value)
            # --- Chọn Reason ---
            reason_value = self.extension.Random_Value_With_Type_AriaControls(self.input_ReasonCode)
            print("Giá trị Reason được chọn:", reason_value)
            # --- Chọn Agent Type sau khi Promote ---
            newagenttype_value = self.extension.Random_Value_With_Type_AriaControls(self.input_AgentTypeAfterPromote)
            if newagenttype_value is None:
                continue
            # --- Chọn New Org sau khi Promote ---
            neworg_value = self.extension.Random_Value_With_Type_AriaControls(self.input_NewOrg)
            # --- Điều kiện dừng vòng lặp ---
            if newagenttype_value is not None and neworg_value is True:
                print("Giá trị Agent Type mới được chọn:", newagenttype_value)
                print("New Organizaton không bấm được")
                break
            if newagenttype_value is not None and neworg_value is not None:
                # Có cả 2 thì in hết
                print("Giá trị Agent Type mới được chọn:", newagenttype_value)
                print("Giá trị Org mới được chọn:", neworg_value)
                break
            time.sleep(2)
    # --- End Promotion ---

    # --- Demotion ---
    def input_info_AddDemote(self):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Code ---
            agent_code_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_AgentCode)
            print("Giá trị Agent Code được chọn:", agent_code_value)
            if agent_code_value is None or "CAO" in agent_code_value:
                continue
            # --- Chọn Effective Date ---
            effective_value = datetime.date.today().strftime("%d/%m/%Y")
            effective_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            effective_input.clear()
            effective_input.send_keys(effective_value)
            print("Giá trị Effective Date được chọn:", effective_value)
            # --- Chọn Reason ---
            reason_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Reason)
            print("Giá trị Reason được chọn:", reason_value)
            # --- Chọn Agent Type sau khi Demote ---
            newagenttype_value = self.extension.Random_Value_With_Type_AriaControls(self.input_AgentTypeAfterDemote)
            if newagenttype_value is None:
                continue
            # --- Chọn New Org sau khi Demote ---
            neworg_value = self.extension.Random_Value_With_Type_AriaControls(self.input_NewOrgDemote)
            # --- Điều kiện dừng vòng lặp ---
            if newagenttype_value is not None and neworg_value is True:
                print("Giá trị Agent Type mới được chọn:", newagenttype_value)
                print("New Organizaton không bấm được")
                break
            if newagenttype_value is not None and neworg_value is not None:
                # Có cả 2 thì in hết
                print("Giá trị Agent Type mới được chọn:", newagenttype_value)
                print("Giá trị Org mới được chọn:", neworg_value)
                break
    # --- End Demotion ---

    # --- Terminate ---
    def input_info_AddTer(self):
        while True:
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Code ---
            agent_code_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_AgentCode)
            print("Giá trị Agent Code được chọn:", agent_code_value)
            if agent_code_value is None or "CAO" in agent_code_value:
                continue
            # --- Chọn Effective Date ---
            effective_value = datetime.date.today().strftime("%d/%m/%Y")
            effective_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            effective_input.clear()
            effective_input.send_keys(effective_value)
            print("Giá trị Effective Date được chọn:", effective_value)
            # --- Chọn Reason ---
            reason_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Reason)
            print("Giá trị Reason được chọn:", reason_value)
            # --- Điều kiện dừng vòng lặp ---
            if agent_code_value is not None:
                break
    # --- End Terminate ---
    
    # --- Rein ---
    def input_info_AddRein(self):
        while True:
            # --- Chọn Agent Code ---
            agent_code_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_AgentCode)
            print("Giá trị Agent Code được chọn:", agent_code_value)
            if agent_code_value is None or "CAO" in agent_code_value:
                continue
            # --- Chọn Place Of Issue ---
            pos_value = self.extension.Random_Value_With_Type_AriaControls(self.input_PlaceOfIssue)
            print("Giá trị Place of issue được chọn:", pos_value)
            # --- Chọn Place Of Birth ---
            pob_value = "Tỉnh"+self.extension.Random_Value_String(8)
            pob_input = self.wait.until(EC.element_to_be_clickable(self.input_PlaceOfBirth))
            pob_input.clear()
            pob_input.send_keys(pob_value)
            print("Giá trị Place of birth được chọn:", pob_value)
            # --- Nhập Marital Status ---
            marital_status_value = self.extension.Random_Value_With_Type_AriaControls(self.input_MaritalStatus)
            print("Giá trị Marital Status được chọn:", marital_status_value)
            # --- Nhập Phone Number + Email ---
            phonenumber_value = self.extension.Random_Value_Number()
            phonenumber_input = self.wait.until(EC.element_to_be_clickable(self.input_PhoneNumber))
            phonenumber_input.clear()
            phonenumber_input.send_keys(phonenumber_value)
            print("Giá trị Phone Number được chọn:", phonenumber_value)
            email_value = self.extension.Random_Value_String(8)+"@gmail.com"
            email_input = self.wait.until(EC.element_to_be_clickable(self.input_Email))
            email_input.clear()
            email_input.send_keys(email_value)
            print("Giá trị Email được chọn:", email_value)
            # --- Nhập Education + Career ---
            education_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Education)
            print("Giá trị Education được chọn:", education_value)
            career_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Career)
            print("Giá trị Career được chọn:", career_value)
            # --- Click Checkbox để sao chép giá trị ---
            Checkbox = self.wait.until(EC.element_to_be_clickable(self.input_Checkbox_CopyAddress))
            Checkbox.click()
            # --- Chọn MOF Date ---
            mofdate_value = self.extension.Random_Value_Date_Equal_Less_Today(15)
            mofdate_input = self.wait.until(EC.element_to_be_clickable(self.input_MofDate))
            mofdate_input.clear()
            mofdate_input.send_keys(mofdate_value)
            print("Giá trị MOF Date được chọn:", mofdate_value)
            if agent_code_value is not None:
                break
    # --- End Rein ---

    # --- Transfer ---
    def input_info_AddTransfer(self):
        while True:
            time.sleep(1)
            # --- Chọn Channel ---
            channel_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Channel)
            print("Giá trị Channel được chọn:", channel_value)
            # --- Chọn Agent Code ---
            agent_code_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_AgentCode)
            if agent_code_value is None or "CAO" in agent_code_value:
                continue
            print("Giá trị Agent Code được chọn:", agent_code_value)
            # --- Chọn Effective Date ---
            effective_value = datetime.date.today().strftime("%d/%m/%Y")
            effective_input = self.wait.until(EC.element_to_be_clickable(self.input_EffectiveDate))
            effective_input.clear()
            effective_input.send_keys(effective_value)
            print("Giá trị Effective Date được chọn:", effective_value)
            # --- Chọn Reason ---
            reason_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Reason)
            print("Giá trị Reason được chọn:", reason_value)
            # --- Chọn New Reporting To ---
            oldreport_element = self.wait.until(EC.presence_of_element_located(self.oldreporting))
            oldreport = oldreport_element.get_attribute("value")
            print("Reporting cũ:", oldreport)
            newreport = self.extension.Random_Value_With_Type_AriaControls(self.input_NewReportingTo)
            print("Giá trị New Reporting To mới được chọn:", newreport)
            if newreport is None or newreport == oldreport:
                print("---Report mới & Report cũ bằng nhau---", oldreport)
                continue
            # --- Chọn New Org ---
            flag = self.extension.is_organization_required()
            print("Flag =", flag)
            if flag == 1:
                neworg = self.extension.Random_Value_With_Type_AriaControls(self.input_NewOrg)
                if neworg is not None:
                    print("Giá trị New Organization mới được chọn:", neworg)
                    break
            else:
                break
    # --- End Transfer ---

    # --- Appoint Control --- 
    def input_info_AddAppoint_Control(self, channel, agent_type):
        # --- Chọn Channel ---
        channel_value = self.extension.Random_Value_With_Type_AriaControls_Control(self.input_Channel, channel)
        print("Giá trị Channel được chọn:", channel_value)
        # --- Chọn Agent Type ---
        while True:
            agent_type_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu_Control(self.input_AgentType, agent_type)
            if agent_type_value is not None:
                print("Giá trị Agent Type được chọn:", agent_type_value)
                break
            else:
                print("Agent Type = None → thử lại...")
        # --- Nhập First + Last Name ---
        firstname_value = self.extension.Random_Value_String(8)
        firstname_input = self.wait.until(EC.element_to_be_clickable(self.input_FirstName))
        firstname_input.send_keys(firstname_value)
        print("Giá trị First Name được chọn:", firstname_value)
        lastname_value = self.extension.Random_Value_String(8)
        lastname_input = self.wait.until(EC.element_to_be_clickable(self.input_LastName))
        lastname_input.send_keys(lastname_value)
        print("Giá trị Last Name được chọn:", lastname_value)
        # --- Nhập ID Number + Date Of Issue + Place Of Issue ---
        idnumber_value = self.extension.Random_Value_String(8)
        idnumber_input = self.wait.until(EC.element_to_be_clickable(self.input_IDNumber))
        idnumber_input.send_keys(idnumber_value)
        print("Giá trị ID Number được chọn:", idnumber_value)
        dos_value = self.extension.Random_Value_Date_Equal_Less_Today(15)
        dos_input = self.wait.until(EC.element_to_be_clickable(self.input_DateOfIssue))
        dos_input.clear()
        dos_input.send_keys(dos_value)
        print("Giá trị Date of issue được chọn:", dos_value)
        pos_value = self.extension.Random_Value_With_Type_AriaControls(self.input_PlaceOfIssue)
        print("Giá trị Place of issue được chọn:", pos_value)
        # --- Nhập Gender + Date Of Birth + Place Of Birth ---
        gender_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Gender)
        print("Giá trị Gender được chọn:", gender_value)
        dob_value = self.extension.Random_Value_Date_Less_Today(18,60)
        dob_input = self.wait.until(EC.element_to_be_clickable(self.input_DateOfBirth))
        dob_input.clear()
        dob_input.send_keys(dob_value)
        print("Giá trị Date of birth được chọn:", dob_value)
        pob_value = "Tỉnh"+self.extension.Random_Value_String(8)
        pob_input = self.wait.until(EC.element_to_be_clickable(self.input_PlaceOfBirth))
        pob_input.send_keys(pob_value)
        print("Giá trị Place of birth được chọn:", pob_value)
        # --- Nhập Marital Status + Phone number + Email + Education + Career ---
        marital_status_value = self.extension.Random_Value_With_Type_AriaControls(self.input_MaritalStatus)
        print("Giá trị Marital Status được chọn:", marital_status_value)
        phonenumber_value = self.extension.Random_Value_Number()
        phonenumber_input = self.wait.until(EC.element_to_be_clickable(self.input_PhoneNumber))
        phonenumber_input.send_keys(phonenumber_value)
        print("Giá trị Phone Number được chọn:", phonenumber_value)
        email_value = self.extension.Random_Value_String(8)+"@gmail.com"
        email_input = self.wait.until(EC.element_to_be_clickable(self.input_Email))
        email_input.send_keys(email_value)
        print("Giá trị Email được chọn:", email_value)
        education_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Education)
        print("Giá trị Education được chọn:", education_value)
        career_value = self.extension.Random_Value_With_Type_AriaControls(self.input_Career)
        print("Giá trị Career được chọn:", career_value)
        # --- Nhập Province/City + District + Ward + Address ---
        city_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_ProvinceCity)
        print("Giá trị Province/City được chọn:", city_value)
        district_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_District)
        print("Giá trị District được chọn:", district_value)
        ward_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_Ward)
        print("Giá trị Ward được chọn:", ward_value)
        address_value = self.extension.Random_Value_String(8)
        address_input = self.wait.until(EC.element_to_be_clickable(self.input_Address))
        address_input.send_keys(address_value)
        print("Giá trị Address được chọn:", address_value)
        # --- Click Checkbox để sao chép giá trị ---
        Checkbox = self.wait.until(EC.element_to_be_clickable(self.input_Checkbox_CopyAddress))
        Checkbox.click()
        # --- Nhập Introducer + Introduce ID Number + MOF No + MOF Date ---
        while True:
            introducer_value = self.extension.Random_Value_With_Type_Async_Dropdown_Menu(self.input_Introducer)
            print("Giá trị Introducer được chọn:", introducer_value)
            # Nếu giá trị KHÔNG chứa "CAO" thì thoát vòng lặp
            if "CAO" not in introducer_value: #and "CDO" not in introducer_value:
                break
        introduce_id_value = self.extension.Random_Value_Number()
        introduce_id_input = self.wait.until(EC.element_to_be_clickable(self.input_IntroducerID))
        introduce_id_input.send_keys(introduce_id_value)
        print("Giá trị Introduce ID Number được chọn:", introduce_id_value)
        mofno_value = self.extension.Random_Value_Number()
        mofno_input = self.wait.until(EC.element_to_be_clickable(self.input_MofNo))
        mofno_input.send_keys(mofno_value)
        print("Giá trị MOF No được chọn:", mofno_value)
        mofdate_value = self.extension.Random_Value_Date_Equal_Less_Today(15)
        mofdate_input = self.wait.until(EC.element_to_be_clickable(self.input_MofDate))
        mofdate_input.clear()
        mofdate_input.send_keys(mofdate_value)
        print("Giá trị MOF Date được chọn:", mofdate_value)
    # --- End Appoint Control ---