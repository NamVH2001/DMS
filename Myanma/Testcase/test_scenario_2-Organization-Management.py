# import time
# from POM.POM_Organization_Management import DMS_Organization_Hierarchy, DMS_Partner, DMS_Organization_List
# from POM.POM_AgentManagement import DMS_Agent_Hierarchy
# from Utils.Master_Define import Master_Define

# # #--------------------------------------------------------------------------------------#
# # # Test case 1: login
# # def test_case_Login_DMS(logged_in_driver):
# #     # (optional) chờ để quan sát
# #     time.sleep(3)
# #     # Kiểm tra kết quả (verify login thành công)
# #     assert "Distribution Management System" in logged_in_driver.page_source, ">>>Login không thành công<<<" #page_source là lấy toàn bộ đoạn code html của trang hiện tại

# #--------------------------------------------------------------------------------------#
# #Test case 2: Vào menu Organization Hierarchy và tạo mới
# def test_Organization_Hierarchy(logged_in_driver):
#     org_page = DMS_Organization_Hierarchy(logged_in_driver)
#     # Click menu cha
#     org_page.click_Organization_Management()
#     # Click menu tab Organization Hierarchy
#     org_page.click_Organization_Hierarchy()
#     # Click button Create Org Hierarchy
#     org_page.click_button_Create_OrgHierarchy()
#     # Input thông tin tạo Org Hierarchy
#     org_page.input_info_Create_OrgHierarchy()
#     # Nhấn Save & Confirm
#     org_page.click_button_Save()
#     org_page.click_button_Confirm()
#     # Đợi element chứa "Expect" hiển thị
#     msg = Master_Define.wait_for_message(logged_in_driver, 10)
#     print(f"[DEBUG] Message text: {msg!r}")  # debug
#     if not msg:
#         assert False, "❌ Không bắt được message nào hoặc message rỗng."
#     elif "successfully" in msg.lower():
#         print(f"✅ Thành công: {msg}")
#         assert True
#     else:
#         assert False, f"❌ Nhận được error: {msg}"

# #--------------------------------------------------------------------------------------#
# # Test case 3: Vào menu Partner Management và tạo mới
# def test_Partner(logged_in_driver):
#     org_page = DMS_Organization_Hierarchy(logged_in_driver)
#     partner_page = DMS_Partner(logged_in_driver)
#     # Click menu cha
#     org_page.click_Organization_Management()
#     # Click menu tab Partner Management
#     partner_page.click_Partner_Management()
#     # Click button create Partner Management
#     partner_page.click_button_Create_Partner()
#     # Input thông tin tạo Partner
#     partner_page.input_info_Create_Partner()
#     # Nhấn Save & Confirm
#     partner_page.click_button_Save()
#     partner_page.click_button_Confirm()
#     # Đợi element chứa "Expect" hiển thị
#     msg = Master_Define.wait_for_message(logged_in_driver, 10)
#     print(f"[DEBUG] Message text: {msg!r}")  # debug
#     if not msg:
#         assert False, "❌ Không bắt được message nào hoặc message rỗng."
#     elif "successfully" in msg.lower():
#         print(f"✅ Thành công: {msg}")
#         assert True
#     else:
#         assert False, f"❌ Nhận được error: {msg}"

# #--------------------------------------------------------------------------------------#
# # Test case 4: Vào menu Organization List và tạo mới
# def test_Org_List(logged_in_driver):
#     org_page = DMS_Organization_Hierarchy(logged_in_driver)
#     orglist_page = DMS_Organization_List(logged_in_driver)
#     # Click menu cha
#     org_page.click_Organization_Management()
#     # Click menu tab Organization List
#     orglist_page.click_Org_List()
#     # Click button create Organization
#     orglist_page.click_button_Create_Org()
#     # Input thông tin tạo Organization
#     orglist_page.input_info_Create_Organization()
#     # Nhấn Save & Confirm
#     orglist_page.click_button_Save()
#     orglist_page.click_button_Confirm()
#     # Đợi element chứa "Expect" hiển thị
#     msg = Master_Define.wait_for_message(logged_in_driver, 10)
#     print(f"[DEBUG] Message text: {msg!r}")  # debug
#     if not msg:
#         assert False, "❌ Không bắt được message nào hoặc message rỗng."
#     elif "successfully" in msg.lower():
#         print(f"✅ Thành công: {msg}")
#         assert True
#     else:
#         assert False, f"❌ Nhận được error: {msg}"

# #--------------------------------------------------------------------------------------#
# # Test case 5 (Critical): Khởi tạo - Full luồng tạo Org theo cấp mong muốn và Cấp đại lý theo thứ tự mong muốn
# def test_FullFlow_Org_AssignAgent(logged_in_driver):
#     org_page = DMS_Organization_Hierarchy(logged_in_driver)
#     partner_page = DMS_Partner(logged_in_driver)
#     agent = DMS_Agent_Hierarchy(logged_in_driver)
#     # Input thông tin 
#     Channel = "Banca Inhouse" # Chọn Channel
#     Layers = "4 Layer" # Chọn No. Of Layers
#     list_orgtype = ["Nation Wide","Territory","Area","Office"] # Chọn Org Type ở Hierarchy Detail
#     list_agent_type = ["CDO - Distribution Head","IL - IL (BI Unit Manager)","IS - IS (BI Financial Consultant)"] # Tạo cấp đại lý
#     list_group_type = ["Staff Manager","Agency","Agency"] # Chọn group type tương ứng
#     list_level = ["1","2","3"] # Cấp tương ứng
#     movement_type = "Appointment"
#     # Đi tới menu Create Org hierarchy
#     org_page.click_Organization_Management()
#     org_page.click_Organization_Hierarchy()
#     org_page.click_button_Create_OrgHierarchy()
#     # -----------------------------#
#     hierarchy_name = org_page.input_info_Create_OrgHierarchy_Control(Channel, Layers, list_orgtype)
#     # Nhấn Save & Confirm
#     org_page.click_button_Save()
#     org_page.click_button_Confirm()
#     time.sleep(2)
#     # Đi tới menu Create Partner
#     org_page.click_Organization_Management()
#     partner_page.click_Partner_Management()
#     partner_page.click_button_Create_Partner()
#     # Input thông tin tạo Partner
#     partner_page.input_info_Create_Partner_Control(Channel, hierarchy_name)
#     # Nhấn Save & Confirm
#     partner_page.click_button_Save()
#     partner_page.click_button_Confirm()
#     time.sleep(2)
#     # Đi tới menu Create Partner
#     for agent_type, group_type, level in zip(list_agent_type, list_group_type, list_level):
#         agent.click_Agent_Management()
#         agent.click_Agent_Hierarchy()
#         agent.click_button_Create_AgentHierarchy()
#         print(f"=== Đang xử lý: AgentType={agent_type}, GroupType={group_type}, Level={level} ===")
#         agent.input_info_Create_AgentHierarchy_Control(Channel, agent_type, group_type, level, movement_type)
#         # Nhấn Save & Confirm
#         agent.click_button_Save()
#         agent.click_button_Confirm()
#         print(">>> Hoàn thành thao tác cho agent này\n")
#         time.sleep(2)

#     # Đợi element chứa "Expect" hiển thị
#     msg = Master_Define.wait_for_message(logged_in_driver, 5)
#     print(f"[DEBUG] Message text: {msg!r}")  # debug
#     if not msg:
#         assert False, "❌ Không bắt được message nào hoặc message rỗng."
#     elif "successfully" in msg.lower():
#         print(f"✅ Thành công: {msg}")
#         assert True
#     else:
#         assert False, f"❌ Nhận được error: {msg}"

# #--------------------------------------------------------------------------------------#
# # Test case 6 (Critical): Nối tiếp - Full luồng tạo - tạo tiếp Org sau khi đã phân quyền cho partner đã tạo để chức năng thấy partner
# def test_FullFlow_Org_AssignAgent2(logged_in_driver):
#     org_page = DMS_Organization_Hierarchy(logged_in_driver)
#     orglist_page = DMS_Organization_List(logged_in_driver)
#     # Input thông tin ban đầu cần tạo
#     Channel = "Banca Inhouse" # Chọn Channel
#     list_org = 3 # Truyền số Node Org cần tạo ra xác định từ hàm - test_FullFlow_Org_AssignAgent - dựa trên node layer
#     retry_count = 0 # Không điều chỉnh số này
#     while True:
#         retry_count += 1
#         # --- Nếu quá số lần retry thì thoát luôn ---
#         if retry_count > list_org:
#             print("!---Vượt quá số lần thử cho phép → thoát vòng lặp.")
#             break
#         # Click menu cha
#         org_page.click_Organization_Management()
#         # Click menu tab Organization List
#         orglist_page.click_Org_List()
#         # Click button create Organization
#         orglist_page.click_button_Create_Org()
#         # Input thông tin tạo Organization
#         orglist_page.input_info_Create_Organization_Control(Channel)
#         # Nhấn Save & Confirm
#         orglist_page.click_button_Save()
#         orglist_page.click_button_Confirm()
#         time.sleep(2)
#     # Đợi element chứa "Expect" hiển thị
#     msg = Master_Define.wait_for_message(logged_in_driver, 10)
#     print(f"[DEBUG] Message text: {msg!r}")  # debug
#     if not msg:
#         assert False, "❌ Không bắt được message nào hoặc message rỗng."
#     elif "successfully" in msg.lower():
#         print(f"✅ Thành công: {msg}")
#         assert True
#     else:
#         assert False, f"❌ Nhận được error: {msg}"