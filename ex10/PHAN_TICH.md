# Phân tích và thiết kế: tách chuỗi tìm kiếm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tách chuỗi | Chuỗi a-z; khoảng trắng và chữ hoa được chuẩn hóa | `Có <k> cách tách. Gợi ý: <từ> ...` | Chuỗi sai ký tự: `Lỗi: Chuỗi chỉ được gồm chữ cái a-z không dấu`; không tách được: dòng không tách |
| 2. Thêm từ khóa | Chuỗi 2–20 chữ a-z, chưa trùng | `Đã thêm <từ>. Từ điển có <k> từ.` | Sai/đã có: `Lỗi: <thông báo>` |
| 3. Xem từ điển | Không nhập dữ liệu | Từ khóa xếp chữ cái, cách nhau bởi `, ` | Từ điển luôn có ít nhất 18 từ |
| 4. Đo | Không nhập dữ liệu | Bảng k = 6, 8, 10 | Không đổi từ điển |
| 5. Thoát | Không nhập dữ liệu | `Đã lưu từ điển. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích count_slow

Cây lời gọi count_slow("sacduphong", ...):

Chuỗi có ít nhất các nhánh:

```text
count_slow("sacduphong")
├─ count_slow("duphong")  sau "sac"
│  ├─ count_slow("phong") sau "du"
│  └─ count_slow("") sau "duphong"
└─ count_slow("")       sau "sacduphong"
```

Một nhánh khác từ `"sac"` rồi `"du"` rồi `"phong"`. Các lời gọi giống hậu tố, ví dụ chuỗi rỗng, `"phong"` và `"duphong"`, có thể xuất hiện qua nhiều đường.

| Số lần lặp k | Số lời gọi bản cũ |
|---|---|
| 1 | |
| 2 | |
| k | |

Đối với chuỗi `"sacduphong"` lặp k lần, mỗi bước có thể dùng nhiều từ khóa chồng lấn, nên gọi thêm nhiều nhánh. Bản cũ không ghi nhớ hậu tố; số lượng lời gọi tăng theo hàm Fibonacci/dạng luỹ thừa theo k và là Ω(k) đến O(m^n) tổng quát. Với mẫu lặp thực tế, thời gian tăng nhanh: k=6, 8, 10 lần rõ rệt là thảm hoạ.

## 3. Thiết kế count_fast, best_split và số đo

Phiên bản Python, máy đo:

| Số lần lặp | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 6 | | |
| 8 | | |
| 10 | | |

Kết quả đo thực tế:

| Số lần lặp | Bản cũ (ms) | Bản mới (ms) |
|---:|---:|---:|
| 6 | 2.025 | 0.115 |
| 8 | 18.563 | 0.152 |
| 10 | 97.177 | 0.121 |

Với `count_fast`, mỗi vị trí `i` duyệt một lần qua m từ khóa để thử tiền tố; mỗi vị trí cộng DP[i+len(word)]. Đó là O(nm) thời gian và O(n) bộ nhớ. `best_split` làm tương tự rồi giữ danh sách tốt nhất; so lexicographic chỉ tạo O(n) danh sách, nên thực tế vẫn O(nm) với n ≤ 300.

## Nghiên cứu mở rộng

lru_cache: cache_info, maxsize, hashable:

- `functools.lru_cache(maxsize=N)` giữ tối đa N kết quả hàm gần đây nhất; `None` nghĩa là không giới hạn kích thước.
- `cache_info()` cho số lần truy cập trúng cache (`hits`), số lần tính mới (`misses`), kích thước tối đa và kích thước hiện tại.
- Tham số hàm phải là hashable vì chúng được dùng làm khóa của từ điển cache. `list` không hashable, tuple có hash nếu các phần tử cũng hashable.
- Cache giữ kết quả và khóa trong bộ nhớ; bộ nhớ tăng theo số trạng thái cache và kích thước kết quả.

Kết quả nghien_cuu.py:

Đặt cache lên hàm nhận `keywords` là list gây `TypeError: unhashable type: 'list'`. Cách sửa: truyền tuple, không đổi từ điển gốc.

Với chuỗi lặp 10 lần: `maxsize=None` đạt `59049 cách`, `hits=20`, `misses=31`, `currsize=31`. `maxsize=2` cũng cho cùng kết quả trong lần đo này, với `currsize=2`, nhưng có thể bỏ trạng thái cũ nên miss nhiều hơn.

Nguồn đã đọc:

1.
2.

1. Python Software Foundation, “functools — Higher-order functions and operations on callable objects”, https://docs.python.org/3/library/functools.html
2. Python Software Foundation, “lru_cache” trong Python 3 library documentation, https://docs.python.org/3/library/functools.html#functools.lru_cache
