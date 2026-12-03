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
    for i, p in enumerate(passengers, 1):
        print(f"{i}. {format_passenger(p)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    print("Chọn cách xem:")
    choice = input().strip()
    
    if choice == "1":
        if not passengers:
            print("Danh sách hành khách trống.")
            return
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif choice == "2":
        print("Số hành khách:")
        k_text = input()
        try:
            k = parse_count(k_text)
            top = first_k(passengers, k)
            if not top:
                print("Danh sách hành khách trống.")
            else:
                print_list(top)
        except ValueError as e:
            print(f"Lỗi: {e}")
    elif choice == "3":
        print("Số hành khách:")
        k_text = input()
        try:
            k = parse_count(k_text)
            top = last_k(passengers, k)
            if not top:
                print("Danh sách hành khách trống.")
            else:
                print_list(top)
        except ValueError as e:
            print(f"Lỗi: {e}")
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    print("Mã đặt chỗ:")
    code = input()
    print("Họ tên:")
    name = input()
    print("Hành lý (kg):")
    kg = input()
    
    try:
        pos = check_in(passengers, code, name, kg)
        print(f"Đã check-in {normalize_code(code)} ở vị trí {pos}/{len(passengers)}.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    print("Chọn cách tìm:")
    choice = input().strip()
    
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    
    print("Mã đặt chỗ:")
    code = input()
    
    if choice == "1":
        p, steps = find_linear(passengers, code)
        if p:
            print(f"Tìm tuần tự: {format_passenger(p)} (so sánh {steps} mã).")
        else:
            print(f"Tìm tuần tự: không có {code.strip().upper()} (so sánh {steps} mã).")
    else:
        p, steps = find_early_stop(passengers, code)
        if p:
            print(f"Tìm có dừng sớm: {format_passenger(p)} (so sánh {steps} mã).")
        else:
            print(f"Tìm có dừng sớm: không có {code.strip().upper()} (so sánh {steps} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()
    
    while True:
        show_menu()
        print("Chọn chức năng (1-5):")
        choice = input().strip()
        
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
