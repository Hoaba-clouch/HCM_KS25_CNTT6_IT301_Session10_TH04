"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            code_text = input("Mã bài: ")
            try:
                article = visit(reader, code_text)
                print(f"Đang đọc: {article}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                article = go_back(reader)
                print(f"Đang đọc: {article}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                article = go_forward(reader)
                print(f"Đang đọc: {article}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("1. Quay lại  2. Tiến tới")
            sub_choice = input("Chọn lịch sử: ").strip()
            if sub_choice == "1":
                items = history(reader, "back")
                print(", ".join(items) if items else "(trống)")
            elif sub_choice == "2":
                items = history(reader, "forward")
                print(", ".join(items) if items else "(trống)")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
