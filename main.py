
from check_in import (
    make_passengers,
    check_in,
    search_sequential,
    search_early_stop,
    baggage_statistics
)


def show_menu():
    print("\n===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def show_passengers(passengers, mode, k=0):
    """Hiển thị toàn bộ, k người đầu hoặc k người cuối."""
    if mode == "1":
        selected = passengers
    elif mode == "2":
        selected = passengers[:k]
    else:
        selected = passengers[-k:] if k > 0 else []

    for index, passenger in enumerate(selected, start=1):
        print(
            f"{index}. {passenger[0]} | {passenger[1]} | "
            f"{passenger[2]} kg"
        )

    if mode == "1":
        print(f"Tổng: {len(passengers)} hành khách")


def main():
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        # Chức năng 1: Xem danh sách.
        if choice == "1":
            print("1. Toàn bộ  2. k người đầu  3. k người cuối")
            mode = input("Chọn cách xem: ").strip()

            if mode not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ.")
                continue

            k = 0

            if mode in ["2", "3"]:
                try:
                    k = int(input("Số hành khách: "))

                    if k <= 0:
                        raise ValueError

                except ValueError:
                    print("Lỗi: Số hành khách phải là số nguyên dương.")
                    continue

            show_passengers(passengers, mode, k)

        # Chức năng 2: Check-in.
        elif choice == "2":
            code = input("Mã đặt chỗ: ")
            name = input("Họ tên: ")
            baggage = input("Hành lý ký gửi (kg): ")

            try:
                position, total = check_in(
                    passengers, code, name, baggage
                )

                print(
                    f"Đã check-in {code.strip().upper()} "
                    f"ở vị trí {position}/{total}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Tra cứu.
        elif choice == "3":
            print("1. Tìm tuần tự  2. Tìm có dừng sớm")
            mode = input("Chọn cách tìm: ").strip()

            if mode not in ["1", "2"]:
                print("Lựa chọn không hợp lệ.")
                continue

            code = input("Mã đặt chỗ: ")

            if mode == "1":
                passenger, comparisons = search_sequential(
                    passengers, code
                )
                method = "Tìm tuần tự"
            else:
                passenger, comparisons = search_early_stop(
                    passengers, code
                )
                method = "Tìm có dừng sớm"

            normalized_code = code.strip().upper()

            if passenger:
                print(
                    f"{method}: {passenger[0]} | {passenger[1]} | "
                    f"{passenger[2]} kg (so sánh {comparisons} mã)."
                )
            else:
                print(
                    f"{method}: không có {normalized_code} "
                    f"(so sánh {comparisons} mã)."
                )

        # Chức năng 4: Thống kê hành lý.
        elif choice == "4":
            total, over_limit = baggage_statistics(passengers)

            print(f"Tổng hành lý: {total} kg")
            print(f"Số hành khách vượt 20 kg: {over_limit}")

        # Chức năng 5: Thoát.
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break


if __name__ == "__main__":
    main()
