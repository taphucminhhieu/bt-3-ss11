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

while True : 
    print('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
 
''')
    choice = int(input("Nhập lựa chọn từ người dùng : "))
    match choice: 
        case 1: 
            # hiển thị danh sách sản phẩmm: 
            print("")
            print("Danh sách sản phẩm hiện tại : ")
            if product_list == []:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for index , prod in enumerate(product_list):
                    print(f"{index + 1}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "f"Giá: {prod['price']} | Số lượng: {prod['quantity']}")
                
        case 2: 
            # thêm sản phẩm 
            print("")
            print("----thêm sản phẩm mới---")
            new_id = int(input("Nhập mã sản phẩm mới : ")).strip().upper()
            new_name = input("nhập tên sản phẩm mới: ").strip()
            new_price = int(input("Nhập giá sản phẩm : "))
            number_produce = int(input("Nhập số lượng sản phẩm: "))
            
            # check âm dương
            if new_price < 0 and number_produce < 0:
                print("Giá/Số lượng không hợp lệ")
                
            # check trùng 
                for  product in product_list : 
                    if product["product_id"] == new_id: 
                        print("trùng dữ liệu")


            new_product = {
                "product_id": new_id,
                "product_name": new_name,
                "price": new_price,
                "quantity": number_produce
            }
            product_list.append(new_product)
            print("thêm sản phẩm ")

        case 3:
            print("\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            find = False
            for pro in product_list:
                if prod["product_id"] == update_id:
                    print(f"Đang cập nhật sản phẩm: {prod['product_name']}")
                    prod["product_name"] = input("Nhập tên mới: ").strip()
                    prod["price"] = int(input("Nhập giá mới: "))
                    prod["quantity"] = int(input("Nhập số lượng mới: "))
                    print("Cập nhật thành công!")
                    find = True
                    break
            
            if not find:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case 4:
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

        case 5: 
            print("Thoát chương trình.Sau đó dừng chương trình.")

             
            