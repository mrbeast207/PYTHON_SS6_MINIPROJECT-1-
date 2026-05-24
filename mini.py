laptop = 0
phone = 0
tablet = 0
while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    choice = input("Mời bạn chọn chức năng (0-4): ")
    if choice == "1":
        print("\n--- BÁO CÁO TỒN KHO ---")
        print(f"Laptop ({laptop}): ", end="")
        for i in range(laptop):
            print("*", end="")
        print()
        print(f"Điện thoại ({phone}): ", end="")
        for i in range(phone):
            print("*", end="")
        print()
        print(f"Máy tính bảng ({tablet}): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()
    elif choice == "2":
        print("\n--- NHẬP KHO ---")
        print("1. Laptop | 2. Phone | 3. Tablet")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))
            if quantity >= 0:
                break
            else:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
        if item_choice == "1":
            laptop += quantity
        elif item_choice == "2":
            phone += quantity
        elif item_choice == "3":
            tablet += quantity
        else:
            print("Mặt hàng không tồn tại.")
    elif choice == "3":
        print("\n--- XUẤT KHO ---")
        print("1. Laptop | 2. Phone | 3. Tablet")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))
            if quantity >= 0:
                break
            else:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
        
        if item_choice == "1":
            if quantity <= laptop:
                laptop -= quantity
                print("Xuất kho thành công.")
            else:
                print("Không đủ hàng! Giao dịch bị hủy.")
        elif item_choice == "2":
            if quantity <= phone:
                phone -= quantity
                print("Xuất kho thành công.")
            else:
                print("Không đủ hàng! Giao dịch bị hủy.")
        elif item_choice == "3":
            if quantity <= tablet:
                tablet -= quantity
                print("Xuất kho thành công.")
            else:
                print("Không đủ hàng! Giao dịch bị hủy.")
        else:
            print("Mặt hàng không tồn tại.")
    elif choice == "4":
        print("\n--- CẢNH BÁO TỒN KHO THẤP ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm)")
    elif choice == "0":
        print("Đang thoát hệ thống...")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")