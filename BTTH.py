raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    choice = int(input("""
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa Họ tên và tính Tuổi
    3. Tạo Mã ID và Email tự động
    4. Thoát chương trình
    =====================================
    Nhập lựa chọn của bạn (1-4):
"""))
    
    match choice:
        case 1:
            print("Chuỗi dữ liệu hiện tại:")
            print(f"'{raw_input}'")
        case 2:
            name_user = raw_input.strip().split(";")[0].strip().title()
            age_user = 2026 - int(raw_input.strip().split(";")[1].strip().title())
            
            print(f"- Họ và tên: {name_user}")
            print(f"- Tuổi hiện tại: {age_user} tuổi")
        case 3:
            name_user = raw_input.strip().split(";")[0].strip().title()
            age_user = raw_input.strip().split(";")[1].strip().title()

            part = name_user.split()

            surname = part[0]
            middle_name = part[1]
            main_name = part[2]

            email = (surname[0] + middle_name[0] + main_name).lower() + "@company.com"

            id = main_name.upper() + str(age_user[-2:])

            print("--- THẺ THÀNH VIÊN MỚI ---")
            print(f"Họ và tên  : {name_user}")
            print(f"Mã ID      : {id}")
            print(f"email      : {email}")
            print("==========================")
        case 4:
            print("Chương trình đã dừng!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            
    
