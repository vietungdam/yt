# PHÂN TÍCH VÀ THIẾT KẾ — BÀI 4: HỆ THỐNG THỨ TỰ LÊN MÁY BAY CỦA VIETJET AIR

## 1. Phân tích Input / Output & Các bẫy dữ liệu (Edge Cases)

### Chức năng 1: Xem thứ tự lên máy bay
- **Input:** Không cần người dùng nhập thêm; đọc danh sách `passengers` hiện tại.
- **Output (thường):** In danh sách đã xếp theo định dạng `<stt>. <mã vé> | <nhóm> | ghế <ghế>`.
- **Output (bẫy danh sách rỗng):** In `Không còn khách chờ`.
- **Bẫy 5:** Không được sửa danh sách gốc `passengers`; không dùng `sort()`/`sorted()`. Giải pháp: sao chép danh sách trước khi chạy `insertion_sort_passengers`.

### Chức năng 2: Check-in hành khách
- **Input:** `mã vé`, `nhóm`, `ghế`.
- **Chuẩn hóa (Bẫy 2):**
  - `vj1007` → `VJ1007`
  - `thường` → `Thường`
  - `25d` → `25D`
- **Output (thường):** `Đã check-in <mã vé>`.
- **Output (bẫy lỗi — Bẫy 3):**
  - Sai mã vé → `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`
  - Trùng mã vé → `Lỗi: Hành khách đã check-in: <mã>`
  - Sai nhóm → `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`
  - Sai ghế → `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`
  - Trùng ghế → `Lỗi: Ghế <ghế> đã có người`

### Chức năng 3: Mời k khách lên máy bay
- **Input:** Số nguyên `k`.
- **Output (thường):** Xóa `k` khách ưu tiên nhất khỏi danh sách chờ và in `Mời lên máy bay: <mã>, <mã>`.
- **Output (bẫy — Bẫy 4):**
  - `k = 0`, `k > n`, hoặc nhập chữ → `Lỗi: Số khách phải từ 1 đến <n>`
  - Nếu hết khách → `Không còn khách chờ`

### Chức năng 4: Thoát
- Kết thúc vòng lặp menu.

---

## 2. Thiết kế khóa so sánh 3 tiêu chí

Để xếp **nhóm tăng dần**, **hàng giảm dần**, **chữ ghế tăng dần**, ta ánh xạ mỗi hành khách thành một bộ 3 (tuple):

```python
boarding_key(passenger) = (group_priority, -row, col)
```

Trong đó:
- `group_priority`: `"Hỗ trợ đặc biệt" -> 0`, `"SkyBoss" -> 1`, `"Thường" -> 2`.
- `-row`: lấy dấu âm của số hàng (`1..40` thành `-1..-40`). Nhờ đó hàng lớn hơn (ví dụ `31` → `-31`) sẽ **nhỏ hơn** hàng nhỏ hơn (`12` → `-12`) khi so sánh tăng dần, đảm bảo hàng cuối lên trước.
- `col`: ký tự `'A'` đến `'F'` so sánh tăng dần (`'A' < 'F'`).

---

## 3. Giải thuật Insertion Sort & Chạy tay trên 6 khách mẫu

### Các bước giải thuật
1. Sao chép danh sách gốc sang `sorted_list`.
2. Duyệt `i` từ `1` đến `len(sorted_list) - 1`:
   - Lưu `current = sorted_list[i]` và `current_key = boarding_key(current)`.
   - Đặt `j = i - 1`.
   - Trong khi `j >= 0` và `boarding_key(sorted_list[j]) > current_key`:
     - Dịch `sorted_list[j]` sang phải (`sorted_list[j + 1] = sorted_list[j]`).
     - Giảm `j` đi 1.
   - Chèn `current` vào vị trí `j + 1`.

### Chạy tay trên 6 khách mẫu
Danh sách ban đầu:
`[VJ1001(Thường,12C), VJ1002(SkyBoss,2A), VJ1003(Thường,31F), VJ1004(Hỗ trợ đặc biệt,18B), VJ1005(Thường,31A), VJ1006(SkyBoss,1C)]`

- **i = 1 (`VJ1002` — SkyBoss, 2A):** `(1, -2, 'A') < (2, -12, 'C')` → chèn lên đầu:
  `[VJ1002, VJ1001, ...]`
- **i = 2 (`VJ1003` — Thường, 31F):** `(2, -31, 'F') < (2, -12, 'C')` → chèn trước `VJ1001`:
  `[VJ1002, VJ1003, VJ1001, ...]`
- **i = 3 (`VJ1004` — Hỗ trợ đặc biệt, 18B):** `(0, -18, 'B')` nhỏ nhất → chèn lên đầu:
  `[VJ1004, VJ1002, VJ1003, VJ1001, ...]`
- **i = 4 (`VJ1005` — Thường, 31A):** `(2, -31, 'A') < (2, -31, 'F')` → chèn trước `VJ1003`:
  `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, ...]`
- **i = 5 (`VJ1006` — SkyBoss, 1C):** `(1, -1, 'C')` đứng sau `VJ1002 (1, -2, 'A')` và trước `VJ1005 (2, -31, 'A')`:
  `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

Kết quả khớp hoàn toàn với màn hình mẫu của đề bài.
