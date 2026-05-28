cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("")
    print("==================================================================")
    print("                  SHOPEE CART MANAGEMENT SYSTEM                   ")
    print("==================================================================")
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong cua mot san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")
    print("==================================================================")
    choice = input("Moi ban chon chuc nang (1-5): ").strip()
    match choice:
        case "1":
            print("\n--- CHI TIET GIO HANG ---")
            print(f"{'STT':<5} | {'Ma SP':<6} | {'Ten San Pham':<25} | {'SL':<3} | {'Don Gia':<12} | {'Thanh Tien':<12}")
            print("-" * 75)
            total_quantity = 0
            total_amount = 0
            for index, item in enumerate(cart_items, start=1):
                item_id, item_name, quantity, price = item
                subtotal = quantity * price
                total_quantity += quantity
                total_amount += subtotal
                print(f"{index:<5} | {item_id:<6} | {item_name:<25} | {quantity:<3} | {price:,.0f}d{f'':<5} | {subtotal:,.0f}d")
            print("-" * 75)
            print(f"==> Tong so luong san pham trong gio: {total_quantity}")
            print(f"==> TONG TIEN THANH TOAN: {total_amount:,.0f}d")
        case "2":
            print("\n--- THEM SAN PHAM MOI / CONG DON SO LUONG ---")
            item_id = input("Nhap ma san pham: ").strip()
            item_name = input("Nhap ten san pham: ").strip()
            quantity_input = input("Nhap so luong: ").strip()
            price_input = input("Nhap don gia: ").strip()
            if not quantity_input.isdigit() or not price_input.isdigit():
                print("Loi: So luong va don gia phai la so nguyen duong!")
                continue
            quantity = int(quantity_input)
            price = int(price_input)
            if quantity <= 0 or price < 0:
                print("Loi: So luong phai lon hon 0 va Don gia khong duoc am!")
                continue
            is_exist = False
            for item in cart_items:
                if item[0].upper() == item_id.upper():
                    item[2] += quantity
                    print(f"Ma san pham {item_id} da ton tai. Da cong don them {quantity} vao gio hang.")
                    is_exist = True
                    break
            if not is_exist:
                cart_items.append([item_id, item_name, quantity, price])
                print(f"Da them moi san pham {item_name} vao gio hang thanh cong.")
        case "3":
            print("\n--- CAP NHAT SO LUONG SAN PHAM ---")
            item_id = input("Nhap ma san pham can cap nhat: ").strip()
            quantity_input = input("Nhap so luong moi: ").strip()
            if not quantity_input.isdigit():
                print("Loi: So luong phai la so nguyen duong!")
                continue
            new_quantity = int(quantity_input)
            if new_quantity <= 0:
                print("Loi: So luong cap nhat phai lon hon 0!")
                continue
            is_exist = False
            for item in cart_items:
                if item[0].upper() == item_id.upper():
                    item[2] = new_quantity
                    print(f"Da cap nhat so luong moi cho san pham {item_id} thanh {new_quantity}.")
                    is_exist = True
                    break
            if not is_exist:
                print("Ma san pham khong ton tai trong gio hang.")
        case "4":
            print("\n--- XOA SAN PHAM KHOI GIO HANG ---")
            item_id = input("Nhap ma san pham muon xoa: ").strip()
            is_exist = False
            for item in cart_items:
                if item[0].upper() == item_id.upper():
                    cart_items.remove(item)
                    print(f"Da xoa hoan toan san pham {item_id} khoi gio hang.")
                    is_exist = True
                    break
            if not is_exist:
                print("Ma san pham khong ton tai trong gio hang.")
        case "5":
            print("\nCam on ban da su dung Shopee Cart Management System. Tam biet!")
            break
        case _:
            print("Lua chon khong hop le. Vui long chon tu 1 den 5.")