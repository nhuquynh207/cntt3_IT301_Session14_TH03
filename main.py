"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            match choice:
                case "1":
                    phone = input("Số điện thoại: ")
                    items = input("Thuốc: ")
                    order_id = add_order(book, phone, items)
                    print(f"Đã tạo đơn: {order_id}")
                case "2":
                    phone = input("Số điện thoại: ")
                    order_ids = orders_of(book, phone)
                    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                    sub_choice = input("Chọn: ").strip()
                    match sub_choice:
                        case "1":
                            print(f"Các đơn: {', '.join(order_ids)}")
                        case "2":
                            medicine, quantity = top_medicine(book, phone)
                            print(f"Mua nhiều nhất: {medicine} ({quantity})")
                        case _:
                            print("Lỗi: Lựa chọn không hợp lệ")
                case "3":
                    order_id = input("Mã đơn: ")
                    phone = cancel_order(book, order_id)
                    print(f"Đã hủy đơn của khách: {phone}")

                case "4":
                    print("Thoát chương trình.")
                    break

                case _:
                    print("Lỗi: Lựa chọn không hợp lệ")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()