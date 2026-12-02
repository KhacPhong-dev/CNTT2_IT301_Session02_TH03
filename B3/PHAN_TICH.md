# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Cách xem `1-3`; chọn `2, 3` nhập thêm `k` (`int > 0`) | `1`: in hết + tổng khách; `2`: `k` người đầu; `3`: `k` người cuối (`k > n` in hết) | Ngoài `1-3`: `Lựa chọn không hợp lệ.`. `k` sai (`<= 0`, chữ, lẻ): `Lỗi: Số hành khách phải là số nguyên dương` |
| 2 | Mã đặt chỗ, họ tên (`str`), hành lý (`int` 0-40) | Chèn đúng chỗ giữ thứ tự tăng dần, in vị trí `i/n` | Sai dạng 2 chữ + 3 số, trùng mã, tên rỗng, kg ngoài `0..40`: giữ nguyên bảng, in `Lỗi: ...` |
| 3 (2 cách tìm) | Cách tìm `1, 2` và mã đặt chỗ (`str`) | Thông tin khách (hoặc báo không có) kèm số mã đã so | Menu phụ khác `1, 2`: báo không hợp lệ; mã sai định dạng: in `Lỗi: ...` |
| 4 | Không nhập | Tổng số kg hành lý và số khách vượt 20 kg | Bảng rỗng: in `0 kg` và `0 hành khách` |
| Menu chính, menu phụ | Số chọn (`str`) | Menu chính `1-4` lặp lại, `5` đóng quầy và dừng | Menu phụ sai in `Lựa chọn không hợp lệ.`; menu chính sai nhắc nhập `1-5` |

## 2. Luồng chương trình

1. Gọi `make_passengers()` lấy bản sao 6 hành khách mẫu đã xếp tăng dần.
2. Lặp `while True`: hiện menu chính và đọc `chon`.
   - `1`: Hỏi cách xem `1-3`; nếu `2` hoặc `3` dùng `parse_count` kiểm tra `k` rồi in `first_k` / `last_k`.
   - `2`: Nhập mã, tên, số kg, gọi `check_in` trong `try...except ValueError` (chuẩn hóa mã, tìm chỗ chèn + chặn trùng mã, kiểm tra tên và kg rồi mới `insert`).
   - `3`: Chọn cách tìm `1` hoặc `2`, chuẩn hóa mã bằng `normalize_code` rồi gọi `find_linear` hoặc `find_early_stop` in kết quả.
   - `4`: Gọi `baggage_stats` in tổng kg và số khách trên 20 kg.
   - `5`: In lời chào rồi `break`. Nhập khác `1-5` thì nhắc nhập lại.

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Nhận xét và Big-O:
- Dừng sớm có lợi khi mã **không có** và nhỏ hơn các mã phía sau (`AA000` gặp `AB123` dừng ở bước 1, `CA000` gặp `CK310` dừng ở bước 3).
- Không lợi hơn khi mã **có trong bảng** (`DN452` cùng dừng ở bước 4) hoặc lớn hơn mọi mã hiện có (`ZZ999` vẫn phải dò hết 6 người).
- Big-O xấu nhất của cả hai cách đều là `O(n)` (như trường hợp `ZZ999` hoặc mã cuối bảng).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- Check-in giữ thứ tự: tìm vị trí chèn ở chỉ số `k` mất khoảng `k` bước so sánh, sau đó `insert` phải dời `n - k` phần tử phía sau sang phải 1 ô. Cộng lại luôn tốn cỡ `n` thao tác nên chi phí là `O(n)`. (Các mục xem, tra cứu, thống kê cũng có Big-O thời gian `O(n)`).
- Chức năng 4 có bộ nhớ phụ `O(1)` vì `baggage_stats` chỉ dùng 2 biến nguyên (`tong_kg`, `so_khach_vuot`) cộng dồn trong vòng lặp, không tạo list phụ nào theo `n`.
