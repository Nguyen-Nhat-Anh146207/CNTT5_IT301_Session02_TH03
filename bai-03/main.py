"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""
from check_in import (make_passengers, format_passenger, normalize_code, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, BAGGAGE_LIMIT)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng "<số thứ tự>. <thông tin>"."""
    for index, p in enumerate(passengers, 1):
        print(f"{index}. {format_passenger(p)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub = input("Chọn cách xem: ").strip()
    if sub == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách.")
    elif sub in ("2", "3"):
        k_text = input("Số hành khách: ")
        try:
            k = parse_count(k_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        selected = first_k(passengers, k) if sub == "2" else last_k(passengers, k)
        print_list(selected)
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    code_text = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý ký gửi (kg): ")
    try:
        pos = check_in(passengers, code_text, name, kg_text)
        clean_code = normalize_code(code_text)
        print(f"Đã check-in {clean_code} ở vị trí {pos}/{len(passengers)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    sub = input("Chọn cách tìm: ").strip()
    if sub not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    clean_code = input("Mã đặt chỗ: ").strip().upper()
    if sub == "1":
        passenger, comparisons = find_linear(passengers, clean_code)
        label = "Tìm tuần tự"
    else:
        passenger, comparisons = find_early_stop(passengers, clean_code)
        label = "Tìm có dừng sớm"
    if passenger is not None:
        print(f"{label}: {format_passenger(passenger)} (so sánh {comparisons} mã).")
    else:
        print(f"{label}: không có {clean_code} (so sánh {comparisons} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(passengers)
        elif choice == "2":
            checkin_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            total_kg, over = baggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {over} hành khách.")
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
