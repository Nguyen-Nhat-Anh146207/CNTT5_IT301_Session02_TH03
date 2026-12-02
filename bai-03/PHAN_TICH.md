# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | `sub: str` (`"1"`, `"2"`, `"3"`); với `2`/`3` nhập thêm `k_text: str` | - `1`: toàn bộ + `Tổng: <n> hành khách.`<br>- `2`: `k` người đầu<br>- `3`: `k` người cuối (`k > n` in tất cả) | `k` không phải số nguyên dương (`0`, `-1`, `2.5`, `ba`, rỗng): `Lỗi: Số hành khách phải là số nguyên dương` |
| 2 (Check-in) | `code_text: str`, `name: str`, `kg_text: str` | `Đã check-in <MÃ> ở vị trí <i>/<n>.` (chèn đúng vị trí để giữ tăng dần) | - Mã sai định dạng (`A1234`, `AB12`): `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`<br>- Mã trùng (`ab123`): `Lỗi: Mã đặt chỗ <MÃ> đã check-in`<br>- Tên trống: `Lỗi: Họ tên không được để trống`<br>- Hành lý ngoài `0..40` hoặc sai kiểu: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` |
| 3 (2 cách tìm) | `sub: str` (`"1"` hoặc `"2"`), `code: str` | `<Cách tìm>: <thông tin> (so sánh <k> mã).` | Không thấy: `<Cách tìm>: không có <MÃ> (so sánh <k> mã).` |
| 4 (Thống kê) | Không cần nhập thêm | `Tổng hành lý: <total> kg. Vượt 20 kg: <over> hành khách.` | Danh sách rỗng: `Tổng hành lý: 0 kg. Vượt 20 kg: 0 hành khách.` |
| Menu chính, menu phụ | `choice: str` | Điều hướng chức năng; `"5"` in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` | - Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
KHỞI TẠO passengers = make_passengers()
LẶP VÔ HẠN:
    In menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    NẾU choice == "1":
        In menu phụ (1 toàn bộ, 2 k đầu, 3 k cuối) -> xử lý hoặc báo lỗi
    NGƯỢC LẠI NẾU choice == "2":
        Nhập mã, tên, hành lý -> gọi check_in(...) trong try/except ValueError
    NGƯỢC LẠI NẾU choice == "3":
        In menu phụ (1 tuần tự, 2 dừng sớm) -> nhập mã -> in kết quả và số lần so sánh
    NGƯỢC LẠI NẾU choice == "4":
        Gọi baggage_stats(passengers) -> in tổng kg và số khách vượt 20 kg
    NGƯỢC LẠI NẾU choice == "5":
        In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" và thoát vòng lặp
    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

**Nhận xét và Big-O:**
- **Khi nào dừng sớm có lợi:** Khi **mã cần tìm không có trong danh sách** và giá trị của nó **nhỏ hơn** các mã ở đầu/giữa (ví dụ `AA000` chỉ tốn `1` bước, `CA000` chỉ tốn `3` bước thay vì `6` bước).
- **Khi nào không có lợi:** Khi **mã có trong danh sách** (cả hai đều dừng đúng tại vị trí tìm thấy, như `DN452` cùng tốn `4` bước) hoặc **mã không có nhưng lớn hơn mọi mã** (`ZZ999`, cả hai đều phải duyệt hết `6` phần tử).
- **Big-O xấu nhất của mỗi cách:** Cả `find_linear` và `find_early_stop` đều có độ phức tạp thời gian trường hợp xấu nhất là **$O(n)$**.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Chi phí check-in giữ thứ tự theo `n`:**
  1. Kiểm tra trùng mã và tìm vị trí chèn phù hợp (từ đầu đến vị trí có mã `>= code`) tốn tối đa **$O(n)$** bước.
  2. Chèn vào đúng vị trí bằng `passengers.insert(idx, ...)` phải dịch chuyển tối đa `n` phần tử phía sau sang phải một ô, cũng tốn **$O(n)$** bước (đặc biệt khi chèn vào đầu danh sách).
  → Tổng chi phí thời gian của `check_in` là **$O(n)$**.
- **Vì sao chức năng 4 (`baggage_stats`) chỉ cần bộ nhớ phụ $O(1)$:** Vì hàm chỉ duyệt qua từng hành khách một lần và cập nhật hai biến số nguyên cố định (`total_kg` và `over_limit`), không tạo thêm danh sách phụ để lọc các hành khách vượt quá `20 kg`.
