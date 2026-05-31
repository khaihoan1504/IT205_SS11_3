"""
Phân tích giải pháp :
- Input: Lựa chọn (1-5), Mã/Tên (String), Giá/Số lượng (Int > 0).
- Output: Danh sách SP (dùng f-string để in), thông báo trạng thái.
- Giải quyết Bẫy (Edge Cases):
  1. Dùng .strip().upper() chuẩn hóa mã SP.
  2 & 3. Quét list bằng vòng lặp for để check mã trùng/tồn tại.
  4. Dùng .isdigit() chặn lỗi ép kiểu cho Giá/Số lượng.
  5. Chặn lỗi nhập menu bằng .isdigit() và match/case _.
"""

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

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, prod in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Số lượng: {prod['quantity']}")

        case 2:
            input_id = input("Nhập mã sản phẩm: ").strip().upper()

            is_duplicate = False
            for prod in product_list:
                if prod["product_id"] == input_id:
                    is_duplicate = True
                    break

            if is_duplicate == True:
                print("Mã sản phẩm bị trùng")
            else:
                input_name = input("Nhập tên sản phẩm: ").strip()
                input_price = input("Nhập giá sản phẩm: ").strip()
                input_qty = input("Nhập số lượng sản phẩm: ").strip()

                if input_price.isdigit() == True and input_qty.isdigit() == True:
                    price = int(input_price)
                    qty = int(input_qty)

                    if price > 0 and qty > 0:
                        new_product = {
                            "product_id": input_id,
                            "product_name": input_name,
                            "price": price,
                            "quantity": qty
                        }
                        product_list.append(new_product)
                        print("Thêm sản phẩm thành công")
                    else:
                        print("Giá/Số lượng không hợp lệ")
                else:
                    print("Giá/Số lượng không hợp lệ")

        case 3:
            input_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            is_found = False
            for prod in product_list:
                if prod["product_id"] == input_id:
                    is_found = True
                    
                    input_name = input("Nhập tên sản phẩm mới: ").strip()
                    input_price = input("Nhập giá sản phẩm mới: ").strip()
                    input_qty = input("Nhập số lượng mới: ").strip()

                    if input_price.isdigit() == True and input_qty.isdigit() == True:
                        price = int(input_price)
                        qty = int(input_qty)

                        if price > 0 and qty > 0:
                            prod["product_name"] = input_name
                            prod["price"] = price
                            prod["quantity"] = qty
                            print("Cập nhật thành công")
                        else:
                            print("Giá/Số lượng không hợp lệ")
                    else:
                        print("Giá/Số lượng không hợp lệ")
                    break 

            if is_found == False:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case 4:
            input_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

            is_found = False
            for prod in product_list:
                if prod["product_id"] == input_id:
                    is_found = True
                    product_list.remove(prod)
                    print("Xóa thành công")
                    break

            if is_found == False:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")