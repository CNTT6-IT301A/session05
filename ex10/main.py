"""Chương trình menu dòng lệnh tách chuỗi tìm kiếm Điện Máy Xanh. Chạy: python main.py"""
from tach_tu_khoa import make_keywords, normalize, count_fast, best_split, add_keyword, benchmark

REPEATS = (6, 8, 10)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - TÁCH CHUỖI TÌM KIẾM =====")
    print("1. Tách chuỗi tìm kiếm")
    print("2. Thêm từ khóa")
    print("3. Xem từ điển")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    keywords = make_keywords()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            text = input("Chuỗi tìm kiếm: ")
            try:
                text = normalize(text)
                ways = count_fast(text, keywords)
                split = best_split(text, keywords)
                if split is None:
                    print("Không tách được: có đoạn chưa có trong từ điển.")
                else:
                    print("Có " + str(ways) + " cách tách. Gợi ý: " + " ".join(split))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "2":
            text = input("Từ khóa: ")
            try:
                word = add_keyword(keywords, text)
                print("Đã thêm " + word + ". Từ điển có " + str(len(keywords)) + " từ.")
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            print(", ".join(sorted(keywords)))
        elif choice == "4":
            print("số lần lặp | bản cũ (ms) | bản mới (ms)")
            for k, ms_old, ms_new in benchmark(REPEATS):
                print(str(k) + " | " + format(ms_old, ".2f") + " | " + format(ms_new, ".2f"))
        elif choice == "5":
            print("Đã lưu từ điển. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
