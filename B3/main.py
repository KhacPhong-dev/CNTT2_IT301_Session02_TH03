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
    stt = 1
    for p in passengers:
        print(f"{stt}. {format_passenger(p)}")
        stt += 1


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    cach_xem = input("Chọn cách xem: ").strip()

    if cach_xem == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif cach_xem == "2":
        nhap_k = input("Số hành khách: ")
        try:
            k = parse_count(nhap_k)
            print_list(first_k(passengers, k))
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif cach_xem == "3":
        nhap_k = input("Số hành khách: ")
        try:
            k = parse_count(nhap_k)
            print_list(last_k(passengers, k))
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    ma_nhap = input("Mã đặt chỗ: ")
    ho_ten = input("Họ tên: ")
    hanh_ly = input("Hành lý ký gửi (kg): ")

    try:
        thu_tu = check_in(passengers, ma_nhap, ho_ten, hanh_ly)
        ma_chuan = passengers[thu_tu - 1][0]
        print(f"Đã check-in {ma_chuan} ở vị trí {thu_tu}/{len(passengers)}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    cach_tim = input("Chọn cách tìm: ").strip()

    if cach_tim != "1" and cach_tim != "2":
        print("Lựa chọn không hợp lệ.")
        return

    ma_nhap = input("Mã đặt chỗ: ")
    try:
        ma = normalize_code(ma_nhap)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    if cach_tim == "1":
        khach, buoc = find_linear(passengers, ma)
        if khach is not None:
            print(f"Tìm tuần tự: {format_passenger(khach)} (so sánh {buoc} mã).")
        else:
            print(f"Tìm tuần tự: không có {ma} (so sánh {buoc} mã).")
    else:
        khach, buoc = find_early_stop(passengers, ma)
        if khach is not None:
            print(f"Tìm có dừng sớm: {format_passenger(khach)} (so sánh {buoc} mã).")
        else:
            print(f"Tìm có dừng sớm: không có {ma} (so sánh {buoc} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            view_menu(passengers)
        elif chon == "2":
            checkin_menu(passengers)
        elif chon == "3":
            find_menu(passengers)
        elif chon == "4":
            tong_kg, so_vuot = baggage_stats(passengers)
            print(f"Tổng hành lý: {tong_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {so_vuot} hành khách.")
        elif chon == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
