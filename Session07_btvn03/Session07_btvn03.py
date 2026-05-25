'''
- input:
    raw_data (str) - đầu bài cho
    choice (int) - tìm chức năng
    search_id (str) - tìm id
- Output:
    chức năng 1: hiển thị ra dữ liệu ban đầu
    chức năng 2: 
        hiển thị danh sách đã chuẩn hóa
    chức năng 3: tìm thấy hiển thị danh sách người tìm, còn không hiển thị "Không tồn tại nhân viên này"
    chức năng 4: Thoát chương trình
- giải pháp:
    tạo menu cho người dùng nhập dùng while true và match case để thực thi chức năng
    case 1: dùng print in dữ liệu ban đầu
    case 2:
        b1: tách nhân viên em sử dụng split("|")
        b2: duyệt qua mảng nhân viên vừa tách lại tách tiếp từng thông tin split(";")
        b3: chuẩn hóa dữ liệu theo đầu bài từng thông tin
        b4: in ra sanh sách
    case 3: 
        nhập id 
        cho biến cờ 
        vẫn tách và duyệt như case 2
        tìm thấy:
            in ra danh sách người tìm
            thay đổi cờ thành True
            break thoát 
        không thấy 
            in ra thông báo không tìm thấy
    case 4: 
    thoát dùng break
'''
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    choice = int(input(f'''
        ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
        1. Hiển thị chuỗi dữ liệu gốc
        2. Chuẩn hóa dữ liệu và in báo cáo
        3. Tìm kiếm nhân viên theo mã ID
        4. Thoát chương trình
        Mời bạn nhập chức năng (1-4):
        '''))
    match choice:
        case 1:
            print(f"'{raw_data}'")
        case 2:
            # tách nhân viên 
            staff_list = raw_data.strip().split("|")
            for i in staff_list:
                # tách  từng nhân viên
                user = i.strip().split(";")
                # chuẩn hóa
                user_id = user[0].strip().upper()
                name = user[1].strip().title()
                phone = user[2].strip().replace("-", "")
                department = user[3].strip().upper()
                if phone.isdigit():
                    phone = "******" + phone[-4:-1]
                else:
                    phone = "Invalid Format"
                print(f"{user_id} | {name} | {phone} | {department}")
        case 3: 
            search_id = input("Nhập mã nhân viên: ").strip().upper()
            staff_list = raw_data.strip().split("|")
            check_list = False
            for i in staff_list:
                user = i.strip().split(";")
                user_id = user[0].strip().upper()
                user_id = user[0].strip().upper()
                name = user[1].strip().title()
                phone = user[2].strip().replace("-", "")
                department = user[3].strip().upper()
                if phone.isdigit():
                    phone = "******" + phone[-4:-1]
                else:
                    phone = "Invalid Format"
                if search_id == user_id:
                    print(f"{user_id} | {name} | {phone} | {department}")
                    check_list = True
                    break
            if check_list == False:
                print("Không tồn tại nhân viên này")
        case 4: 
            print("Thoát chương trình")
            break
        case _:
            print("Không có chức năng này")