"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for item in menu:
                print(item[0] + " | " + item[1] + " | " + money(item[2]))
        elif choice == "2":
            text = input("Ngân sách (đồng): ")
            try:
                budget = parse_budget(text)
                combo = best_combo(menu, budget)
                if not combo:
                    print("Không có món nào vừa ngân sách.")
                else:
                    total = sum(item[2] for item in combo)
                    print("Combo " + money(total) + " (" + str(len(combo)) + " món): " +
                          ", ".join(item[1] for item in combo))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            print("1. Giải pháp 1  2. Giải pháp 2")
            solution = input("Chọn giải pháp: ").strip()
            if solution not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            text = input("Ngân sách (đồng): ")
            try:
                budget = parse_budget(text)
                prices = [item[2] for item in menu]
                if solution == "1":
                    count = count_combos_v1(prices, budget)
                else:
                    count = count_combos_v2(prices, budget)
                print("Có " + str(count) + " combo trong " + money(budget) + ".")
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark(SIZES):
                print(str(n) + " | " + format(ms_v1, ".2f") + " | " + format(ms_v2, ".2f"))
        elif choice == "5":
            print("Chúc ngon miệng!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
