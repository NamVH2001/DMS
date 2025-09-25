import time
from POM.POM_AgentMovement import DMS_Agent_Movement
from Utils.Master_Define import Master_Define

# #--------------------------------------------------------------------------------------#
# # Test case 1: Tạo Appointment
# def test_Appoint_Agent(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Click menu cha
#     agent_movement_page.click_Agent_Movement()
#     # Click tạo mới Case-by-case
#     agent_movement_page.click_button_Create()
#     # Click button Create Agent Appoint
#     agent_movement_page.click_button_AddAppoint()
#     # Input thông tin tạo mới
#     # agent_movement_page.input_info_AddAppoint()
#     agent_movement_page.input_info_AddAppoint()
#     # Nhấn Submit & Confirm
#     agent_movement_page.click_button_Submit()
#     agent_movement_page.click_button_Confirm()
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

# # Test case 1.1: Tạo Appointment - Điều khiển Appoint
# def test_Appoint_Agent2(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Input
#     Channel = "Banca Inhouse"
#     list_agenttype = "IS - IS (BI Financial Consultant)"
#     number_loop = 5 # Số lần lặp thực hiện Appoint
#     retry_count = 0 # Không điều chỉnh số này
#     while True:
#         retry_count += 1
#         # --- Nếu quá số lần retry thì thoát luôn ---
#         if retry_count > number_loop:
#             print("!---Vượt quá số lần thử cho phép → thoát vòng lặp.")
#             break
#         # Click menu cha
#         agent_movement_page.click_Agent_Movement()
#         # Click tạo mới Case-by-case
#         agent_movement_page.click_button_Create()
#         # Click button Create Agent Appoint
#         agent_movement_page.click_button_AddAppoint()
#         # Input thông tin tạo mới
#         # agent_movement_page.input_info_AddAppoint()
#         agent_movement_page.input_info_AddAppoint_Control(Channel, list_agenttype)
#         # Nhấn Submit & Confirm
#         agent_movement_page.click_button_Submit()
#         agent_movement_page.click_button_Confirm()
#         time.sleep(3)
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
# # Test case 4: Tạo Terminate
# def test_Ter_Agent(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Click menu cha
#     agent_movement_page.click_Agent_Movement()
#     # Click tạo mơi Case-by-case
#     agent_movement_page.click_button_Create()
#     # Click button Create Agent Terminate
#     agent_movement_page.click_button_AddTer()
#     # Input thông tin tạo mới
#     agent_movement_page.input_info_AddTer()
#     # Nhấn Save & Confirm
#     agent_movement_page.click_button_Save()
#     agent_movement_page.click_button_Confirm()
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

#--------------------------------------------------------------------------------------#
# Test case 5: Tạo Transfer
def test_Transfer_Agent(logged_in_driver):
    agent_movement_page = DMS_Agent_Movement(logged_in_driver)
    # Click menu cha
    agent_movement_page.click_Agent_Movement()
    # Click tạo mơi Case-by-case
    agent_movement_page.click_button_Create()
    # Click button Create Agent Transfer
    agent_movement_page.click_button_AddTransfer()
    # Input thông tin tạo mới
    agent_movement_page.input_info_AddTransfer()
    # Nhấn Save & Confirm
    agent_movement_page.click_button_Save()
    agent_movement_page.click_button_Confirm()
    # Đợi element chứa "Expect" hiển thị
    msg = Master_Define.wait_for_message(logged_in_driver, 5)
    print(f"[DEBUG] Message text: {msg!r}")  # debug
    if not msg:
        assert False, "❌ Không bắt được message nào hoặc message rỗng."
    elif "successfully" in msg.lower():
        print(f"✅ Thành công: {msg}")
        assert True
    else:
        assert False, f"❌ Nhận được error: {msg}"

# #--------------------------------------------------------------------------------------#
# #Test case 6: Tạo Rein
# def test_Rein_Agent(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Click menu cha
#     agent_movement_page.click_Agent_Movement()
#     # Click tạo mơi Case-by-case
#     agent_movement_page.click_button_Create()
#     # Click button Create Agent Transfer
#     agent_movement_page.click_button_AddRein()
#     # Input thông tin tạo mới
#     agent_movement_page.input_info_AddRein()
#     # Nhấn Save & Confirm
#     agent_movement_page.click_button_Save()
#     agent_movement_page.click_button_Confirm()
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
# # Test case 2: Tạo Promote
# def test_Promote_Agent(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Click menu cha
#     agent_movement_page.click_Agent_Movement()
#     # Click tạo mơi Case-by-case
#     agent_movement_page.click_button_Create()
#     # Click button Create Agent Promote
#     agent_movement_page.click_button_AddPromote()
#     # Input thông tin tạo mới
#     agent_movement_page.input_info_AddPromote()
#     # Nhấn Save & Confirm
#     agent_movement_page.click_button_Save()
#     agent_movement_page.click_button_Confirm()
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
# # Test case 3: Tạo Demote
# def test_Demote_Agent(logged_in_driver):
#     agent_movement_page = DMS_Agent_Movement(logged_in_driver)
#     # Click menu cha
#     agent_movement_page.click_Agent_Movement()
#     # Click tạo mới Case-by-case
#     agent_movement_page.click_button_Create()
#     # Click button Create Agent Demote
#     agent_movement_page.click_button_AddDemote()
#     # Input thông tin tạo mới
#     agent_movement_page.input_info_AddDemote()
#     # Nhấn Save & Confirm
#     agent_movement_page.click_button_Save()
#     agent_movement_page.click_button_Confirm()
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