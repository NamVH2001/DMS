# import time
# from POM.POM_Default import DMS_Login

# #--------------------------------------------------------------------------------------#
# # Test case: login
# def test_case_Login_DMS(driver):
#     web_DMS = DMS_Login(driver)
#     # B1: Mở trang web cần test
#     web_DMS.open("https://frontend-ies-development.unit.vn/test-dms/login")
#     # B2: Thực hiện login
#     username = "devops"
#     password = "Xhdaf81@bd722#"
#     web_DMS.login(username, password)
#     # (optional) chờ để quan sát
#     time.sleep(3)
#     # B3: Kiểm tra kết quả
#     assert web_DMS.is_login_successful(username) is True, ">>>Login không thành công<<<"
