# import pytest
# from POM.POM_AgentManagement import DMS_Agent_Hierarchy
# from Utils.Master_Define import Master_Define

# #--------------------------------------------------------------------------------------#
# #Test case 1: Vào menu Agent Hierarchy và tạo mới
# def test_Agent_Hierarchy(logged_in_driver):
#     agent_hierarchy_page = DMS_Agent_Hierarchy(logged_in_driver)
#     # Click menu cha
#     agent_hierarchy_page.click_Agent_Management()
#     # Click menu tab Agent Hierarchy
#     agent_hierarchy_page.click_Agent_Hierarchy()
#     # Click button Create Agent Hierarchy
#     agent_hierarchy_page.click_button_Create_AgentHierarchy()
#     # Input thông tin tạo Agent Hierarchy
#     agent_hierarchy_page.input_info_Create_AgentHierarchy()
#     # # Nhấn Save & Confirm
#     agent_hierarchy_page.click_button_Save()
#     agent_hierarchy_page.click_button_Confirm()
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
