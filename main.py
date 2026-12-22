"""Chương trình menu dòng lệnh bảng giá Bách Hóa Xanh."""
from bang_gia import make_items, add_item, update_price, sort_by_price, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng mặt hàng."""
    for index, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (index, name, price))


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    items = make_items()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_rows(sort_by_price(items))
        elif choice == "2":
            name = input("Tên mặt hàng: ")
            price_text = input("Giá (đồng/kg): ")
            try:
                added_name = add_item(items, name, price_text)
                print("Đã thêm " + added_name)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            name = input("Tên mặt hàng: ")
            price_text = input("Giá mới (đồng/kg): ")
            try:
                updated_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (updated_name, old_price, new_price))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            k_text = input("Số mặt hàng muốn xem: ")
            try:
                show_rows(cheapest(items, k_text))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "5":
            print("Đang có %d mặt hàng. Tạm biệt!" % len(items))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
