"""Nghiệp vụ gợi ý combo trong ngân sách cho quán Cơm Tấm Phúc Lộc Thọ trên GrabFood.

Thực đơn là list các món [mã món, tên món, giá (đồng)]. Một combo là một tập các món khác nhau (mỗi món nhiều nhất một phần),
không rỗng, tổng giá không vượt ngân sách. Các hàm liệt kê, đếm combo viết bằng ĐỆ QUY.
"""
import timeit

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> "99.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 10.000 đến 2.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Giải pháp 1. Số combo (tập món không rỗng) có tổng giá <= budget; prices là list giá. Không làm đổi prices."""
    total = 0

    def visit(index, current_sum):
        nonlocal total
        if current_sum > budget:
            return
        if index == len(prices):
            if current_sum > 0:
                total += 1
            return
        visit(index + 1, current_sum)
        visit(index + 1, current_sum + prices[index])

    visit(0, 0)
    return total


def count_combos_v2(prices, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt khi ngân sách nhỏ so với thực đơn;
    40 món, ngân sách 200.000đ trong 1 giây. Không làm đổi prices."""
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def visit(index, remaining):
        if index == len(prices):
            return 1
        ways = visit(index + 1, remaining)
        price = prices[index]
        if price <= remaining:
            ways += visit(index + 1, remaining - price)
        return ways

    return visit(0, budget) - 1


def best_combo(menu, budget):
    """Combo có tổng giá lớn nhất không vượt budget; nhiều combo cùng tổng thì chọn combo ít món hơn,
    vẫn bằng thì chọn combo có món đứng trước trong thực đơn (so lần lượt chỉ số món). Trả về list món theo thứ tự thực đơn,
    hoặc [] nếu không món nào vừa ngân sách. Đệ quy."""
    best_items = []
    best_indices = ()
    best_total = 0

    def visit(index, current_total, selected, indices):
        nonlocal best_items, best_indices, best_total
        if current_total > budget:
            return
        if current_total > best_total:
            best_total = current_total
            best_items = [item[:] for item in selected]
            best_indices = indices
        elif current_total == best_total and selected:
            if len(selected) < len(best_items):
                best_items = [item[:] for item in selected]
                best_indices = indices
            elif len(selected) == len(best_items) and indices < best_indices:
                best_items = [item[:] for item in selected]
                best_indices = indices
        if index == len(menu):
            return
        visit(index + 1, current_total, selected, indices)
        chosen = selected + [menu[index]]
        visit(index + 1, current_total + menu[index][2], chosen, indices + (index,))

    visit(0, 0, [], ())
    return best_items


def benchmark(sizes, budget=150000, number=1):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        prices = make_big_prices(n)
        ms_v1 = timeit.timeit(lambda: count_combos_v1(prices, budget), number=number) * 1000 / number
        ms_v2 = timeit.timeit(lambda: count_combos_v2(prices, budget), number=number) * 1000 / number
        rows.append((n, ms_v1, ms_v2))
    return rows
