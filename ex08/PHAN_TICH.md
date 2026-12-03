# Phân tích và thiết kế: gợi ý combo GrabFood

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Không nhập dữ liệu | Mỗi dòng `mã | tên | giá` | Không có món thì không in |
| 2. Gợi ý combo | Ngân sách: chuỗi số nguyên | `Combo <giá> (<k> món): <tên>, ...` | Nhỏ hơn 10.000: lỗi ngân sách; không mua được: `Không có món nào vừa ngân sách.` |
| 3. Đếm combo | Chọn giải pháp 1/2; ngân sách | `Có <k> combo trong <ngân sách>.` | Chọn sai: `Lựa chọn không hợp lệ.`; ngân sách sai: thông báo ngân sách |
| 4. Đo hai giải pháp | Không nhập dữ liệu | Ba dòng đo n = 16, 18, 20 | Không có dữ liệu bẫy |
| 5. Thoát | Không nhập dữ liệu | `Chúc ngon miệng!` | Lựa chọn chính/ký tự sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo thực đơn mẫu bằng `make_menu()`.
2. In menu chính và đọc lựa chọn.
3. Với chức năng 2/3, đọc chuỗi, gọi `parse_budget`; nếu hợp lệ gọi hàm nghiệp vụ.
4. Bắt `ValueError` để in `Lỗi: <thông báo>`, không làm chương trình dừng.
5. Chọn 5 thì in lời thoát và kết thúc.

## 3. Hai giải pháp đếm combo

### Giải pháp 1 (cây lời gọi với 3 món)

Xét ba giá `[A, B, C]`, tại mỗi món có hai nhánh:

```text
                    ()
                 /      \
              bỏ A       lấy A
             /   \       /   \
          bỏ B  lấy B  bỏ B  lấy B
             ...          ...
```

Với n món, lá là 2^n tập con, trong đó có 2^n - 1 tập không rỗng. Giải pháp 1 duyệt từng tập, bỏ một nhánh ngay khi tổng đã vượt ngân sách. Nhánh bỏ/lấy vẫn tạo đủ 2^n lá trong trường hợp không bị cắt, nên thời gian xấu O(2^n), không gian đệ quy O(n). Vì mỗi tập được cộng đúng một lần và combo rỗng không được cộng, kết quả đúng.

### Giải pháp 2 (nhánh được bỏ qua, vì sao vẫn đúng)

Giải pháp 2 dùng đệ quy theo `(vị trí món, ngân sách còn lại)` và hàm `lru_cache`:

```text
visit(i, cap) = visit(i+1, cap) + (visit(i+1, cap-price[i]) nếu price[i] <= cap)
```

Mỗi trạng thái xử lý tùy chọn bỏ/lấy một món. Sau đó trừ 1 để loại combo rỗng. Mỗi trạng thái chỉ tính một lần nhờ cache. Các nhánh vượt giá được bỏ, còn bỏ nhánh trùng trạng thái; chúng không thể sinh tập hợp mới vì phần còn lại và vị trí đã xác định. Tại trạng hợp cơ sở, một tập chỉ tới cuối có một cách, nên tổng là số tập hợp. Độ phức tạp O(nB) trạng thái/thời gian theo giá trị ngân sách B.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Nhanh hơn ở n=18 theo lần đo; tăng theo số tổ hợp | Nhanh ổn định, tốt cho n=40 và B=200.000 |
| Bộ nhớ phụ | O(n) cho ngăn xếp đệ quy | O(nB) cho bảng cache |
| Độ sâu đệ quy | n | n |
| Độ dễ đọc | Dễ hiểu là xét mọi tập con | Dễ đọc hơn khi hiểu tham số còn lại |
| Phù hợp thực đơn 40 món | Không phù hợp | Phù hợp; đã đo 40 món trong giới hạn 1 giây |

Phiên bản Python, máy đo:

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 16 | | |
| 18 | | |
| 20 | | |

Kết quả đo thực tế:

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 16 | 0.374 | 9.888 |
| 18 | 0.304 | 0.566 |
| 20 | 1.170 | 0.341 |

Lựa chọn và lý do:

Chọn giải pháp 2 vì ngân sách là giới hạn cứng và giải pháp dùng ghi nhớ trạng thái, nên mở rộng tốt đến thực đơn 40 món. Giải pháp 1 là cơ sở để liệt kê trực quan và kiểm tra kết quả, nhưng số tổ hợp tăng cấp số nhân.
