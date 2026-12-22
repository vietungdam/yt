"""Chuong trinh menu CLI cho he thong thu tu len may bay Vietjet Air."""

from len_may_bay import (
    board_passengers,
    check_in_passenger,
    format_boarding_order,
    make_passengers,
)


def print_menu():
    """In menu chinh."""
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vong lap chinh cua chuong trinh."""
    passengers = make_passengers()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print(format_boarding_order(passengers))
            print()
        elif choice == "2":
            raw_ticket = input("Mã vé: ")
            raw_group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            raw_seat = input("Ghế: ")
            try:
                ticket = check_in_passenger(passengers, raw_ticket, raw_group, raw_seat)
                print(f"Đã check-in {ticket}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            print()
        elif choice == "3":
            if not passengers:
                print("Không còn khách chờ")
                print()
                continue
            raw_k = input("Số khách muốn mời: ").strip()
            try:
                if not raw_k.isdigit():
                    raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
                k = int(raw_k)
                invited = board_passengers(passengers, k)
                print(f"Mời lên máy bay: {', '.join(invited)}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            print()
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4")
            print()


if __name__ == "__main__":
    main()
