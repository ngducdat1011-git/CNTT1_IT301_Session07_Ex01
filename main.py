"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """In các thuốc và thông tin vùng lưu trữ."""
    for i, drug in enumerate(shelf.items(), start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def main():
    """Vòng lặp menu; lỗi dữ liệu được thông báo và không làm dừng chương trình."""
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_shelf(shelf)

        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            qty_text = input("Số hộp: ")
            try:
                action, drug = receive(shelf, code, name, qty_text)
                if action == "cộng":
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            code = input("Mã thuốc cần tra cứu: ")
            index = shelf.find(code)
            if index is None:
                print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
            else:
                drug = shelf.get(index)
                print(
                    f"Vị trí {index + 1}: {drug[1]}, còn {drug[2]} hộp "
                    f"(so sánh {shelf.checks} mã)."
                )

        elif choice == "4":
            code = input("Mã thuốc: ")
            qty_text = input("Số hộp cần bán: ")
            try:
                drug = sell(shelf, code, qty_text)
                print(f"Đã bán {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
