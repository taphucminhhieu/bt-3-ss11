product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
choice = 0
while True : 
    choice = input('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
nhập lựa chọn (1-5):
''')
    
    
    if not choice.isdigit():
        print("nhập số không được nhập chữ")
        continue


    if choice < '1' or choice > '5':
        print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1-5!")
        continue

    
    match choice: 
        case '1': 
            # hiển thị danh sách sản phẩmm: 
            print("")
            print("Danh sách sản phẩm hiện tại : ")
            if product_list == []:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for index , prod in enumerate(product_list):
                    print(f"{index + 1}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "f"Giá: {prod['price']} | Số lượng: {prod['quantity']}")
                
        case '2': 
            # thêm sản phẩm 
            print("")
            print("----thêm sản phẩm mới---")
            new_id = input("Nhập mã sản phẩm mới : ").strip().upper()
            new_name = input("nhập tên sản phẩm mới: ").strip()
            new_price = input("Nhập giá sản phẩm : ")
            number_produce = input("Nhập số lượng sản phẩm: ")
                           
            # check trùng 
            for  product in product_list : 
                if product["product_id"] == new_id: 
                        print("trùng dữ liệu")
                        break
                else:
                        new_name = input("Nhập tên sản phẩm mới: ").strip()
                        price_str = input("Nhập giá sản phẩm: ")
                        qty_str = input("Nhập số lượng sản phẩm: ")

            # check nhập chữ 
                if not new_price.isdigit():
                    print("nhập số không được nhập chữ cho giá sản phẩm ")
                    continue

                if not number_produce.isdigit():
                    print("nhập số không được nhập chữ cho số lượng sản phẩm ")
                    continue

                if new_price.isdigit() and number_produce.isdigit():
                    price = int(new_price)
                    qty = int(number_produce)
                    
                    if price >= 0 and qty >= 0:
                        new_product = {
                            "product_id": new_id,
                            "product_name": new_name,
                            "price": price,
                            "quantity": qty
                        }
                        product_list.append(new_product)
                        print("Thêm sản phẩm thành công!")
                    else:
                        print("Lỗi: Giá và số lượng phải là số không âm!")
            else:
                    print("Lỗi: Giá và số lượng phải là số nguyên!")

        case '3':
            print("\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            for prod in product_list:
                if prod["product_id"] == update_id:
                    print(f"Đang cập nhật sản phẩm: {prod['product_name']}")
                    new_name = input("Nhập tên mới: ").strip()
                    new_price = input("Nhập giá mới: ")
                    new_qty = input("Nhập số lượng mới: ")
                    
                    if new_price.isdigit() and new_qty.isdigit():
                        prod["product_name"] = new_name
                        prod["price"] = int(new_price)
                        prod["quantity"] = int(new_qty)
                        print("Cập nhật thành công!")
                    else:
                        print("Giá và số lượng phải là số nguyên dương")
                    break  # Dừng vòng lặp sau khi đã cập nhật xong
            else:
                print("Không tìm thấy mã sản phẩm cần cập nhật")


        case '4':
            print("\n--- XÓA SẢN PHẨM ---")
            delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            
            found = False
            for i, prod in enumerate(product_list):
                if prod["product_id"] == delete_id:
                    product_list.pop(i)
                    print(f"Đã xóa sản phẩm: {delete_id}")
                    found = True
                    break
            
            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        case '5': 
            print("Thoát chương trình")
            break
        


             
            