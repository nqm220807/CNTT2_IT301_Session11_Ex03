"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    """In danh sách các mẫu in hiện có."""
    if not templates:
        print("Chưa có mẫu in nào.")
        return
    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def handle_add_template(templates):
    """Đọc mẫu mới từ người dùng và thêm nếu hợp lệ."""
    raw_text = input("Mẫu in: ")
    try:
        add_template(templates, raw_text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_check_template():
    """Menu phụ kiểm tra một mẫu in theo hai chế độ."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    check_mode = input("Chọn cách kiểm tra: ").strip()
    if check_mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_text = input("Mẫu in: ")
    try:
        cleaned_text = clean(raw_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if check_mode == "1":
        print("Hợp lệ" if is_balanced(cleaned_text) else "Không hợp lệ")
    else:
        error_message = check_template(cleaned_text)
        if error_message is None:
            print("Hợp lệ")
        else:
            print(error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                show_templates(templates)
            elif choice == "2":
                handle_add_template(templates)
            elif choice == "3":
                handle_check_template()
            elif choice == "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
