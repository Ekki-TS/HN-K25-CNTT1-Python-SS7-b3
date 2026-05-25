raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)
    if choice == 1:
        print("\nChuỗi dữ liệu gốc:")
        print(raw_data)
    elif choice == 2:
        employees = raw_data.split("|")
        print("\n===== BÁO CÁO NHÂN SỰ =====")
        print(f"{'MÃ NV':<12} {'HỌ TÊN':<20} {'SỐ ĐIỆN THOẠI':<20} {'PHÒNG BAN'}")

        for employee in employees:
            parts = employee.split(";")
            employee_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()
            phone = parts[2].strip().replace("-", "")
            department = parts[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            print(f"{employee_id:<12} {full_name:<20} {phone:<20} {department}")
    elif choice == 3:
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

        employees = raw_data.split("|")

        found = False

        for employee in employees:
            parts = employee.split(";")

            employee_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()
            phone = parts[2].strip().replace("-", "")
            department = parts[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            if employee_id == search_id:
                print("\n===== THÔNG TIN NHÂN VIÊN =====")
                print(f"MÃ NV        : {employee_id}")
                print(f"HỌ TÊN       : {full_name}")
                print(f"SỐ ĐIỆN THOẠI: {phone}")
                print(f"PHÒNG BAN    : {department}")
                found = True
        if found == False:
            print("Không tìm thấy nhân viên")

    elif choice == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")