# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách (menu phụ) | passengers (list) | 1. Toàn bộ: danh sách có STT + dòng Tổng / 2. k đầu: first_k / 3. k cuối: last_k | `Lựa chọn không hợp lệ.` (menu phụ) / `Lỗi: Số hành khách phải là số nguyên dương` (k sai) |
| 2. Check-in | code, name, kg (str từ input) | `Đã check-in <MÃ> ở vị trí <i>/<n>.` | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` / `Lỗi: Mã đặt chỗ <MÃ> đã check-in` / `Lỗi: Họ tên không được để trống` / `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` |
| 3. Tra cứu (menu phụ) | code, choice (str từ input) | Tìm thấy: `<cách tìm>: mã | tên | kg (so sánh <k> mã).` / Không: `<cách tìm>: không có <MÃ> (so sánh <k> mã).` | `Lựa chọn không hợp lệ.` (menu phụ) |
| 4. Thống kê hành lý | passengers (list) | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <n> hành khách.` | (không có) |
| Menu chính | choice (str từ input) | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
MAIN:
1. passengers = make_passengers()
2. Lặp vô hạn:
   a. show_menu()
   b. print "Chọn chức năng (1-5):"
   c. choice = input().strip()
   d. Nếu choice=="1": view_menu(passengers)
      Nếu choice=="2": checkin_menu(passengers)
      Nếu choice=="3": find_menu(passengers)
      Nếu choice=="4": total, over = baggage_stats(passengers); in kết quả
      Nếu choice=="5": in "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!"; break
      Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

VIEW_MENU(passengers):
1. In menu phụ: "1. Toàn bộ  2. k người đầu  3. k người cuối" / "Chọn cách xem:"
2. choice = input().strip()
3. Nếu "1": in toàn bộ + tổng
   Nếu "2": hỏi k → parse_count → first_k → in
   Nếu "3": hỏi k → parse_count → last_k → in
   Khác: in "Lựa chọn không hợp lệ."
4. Bắt ValueError → in "Lỗi: {e}"

CHECKIN_MENU(passengers):
1. Hỏi lần lượt: "Mã đặt chỗ:", "Họ tên:", "Hành lý (kg):"
2. Gọi check_in(passengers, code, name, kg) → pos
3. In f"Đã check-in {normalize_code(code)} ở vị trí {pos}/{len(passengers)}."
4. Bắt ValueError → in "Lỗi: {e}"

FIND_MENU(passengers):
1. In menu phụ: "1. Tìm tuần tự  2. Tìm có dừng sớm" / "Chọn cách tìm:"
2. choice = input().strip()
3. Nếu không phải "1" hoặc "2": in "Lựa chọn không hợp lệ."; return
4. Hỏi "Mã đặt chỗ:" → code
5. Nếu "1": p, steps = find_linear(passengers, code)
   Nếu "2": p, steps = find_early_stop(passengers, code)
6. Nếu p: in f"<tên cách>: {format_passenger(p)} (so sánh {steps} mã)."
   Ngược lại: in f"<tên cách>: không có {code.strip().upper()} (so sánh {steps} mã)."
```

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

**Giải thích:**
- **DN452**: Ở vị trí 4, cả hai cách đều so sánh 4 mã mới tìm thấy.
- **CA000**: Không có trong danh sách. Tìm tuần tự so sánh hết 6 mã. Tìm có dừng sớm: so sánh AB123(1), BK207(2), CK310(3) → CK310 > CA000, dừng tại bước 3.
- **AA000**: Nhỏ hơn mọi mã. Tìm tuần tự so sánh 6 mã. Tìm có dừng sớm: so sánh AB123(1) → AB123 > AA000, dừng ngay tại bước 1.
- **ZZ999**: Lớn hơn mọi mã. Cả hai đều so sánh hết 6 mã.

**Khi nào dừng sớm có lợi:**
- Mã cần tìm nhỏ hơn mã ở giữa danh sách → dừng sớm tiết kiệm lớn.
- Mã không có và nằm "trước" một mã trong danh sách → dừng sớm.

**Khi nào không có lợi:**
- Mã cần tìm ở cuối hoặc lớn hơn tất cả → phải duyệt hết danh sách như tìm tuần tự.
- Mã tìm thấy ở vị trí cuối → cả hai cách y hệt.

**Big-O xấu nhất:**
- Tìm tuần tự: O(n) - luôn duyệt tối đa n phần tử.
- Tìm có dừng sớm: O(n) - trường hợp xấu nhất (mã lớn hơn tất cả) vẫn duyệt n phần tử.
- Tốt nhất của dừng sớm: O(1) (mã nhỏ hơn phần tử đầu).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

**Check-in giữ thứ tự tốn bao nhiêu bước theo n:**
- Tìm vị trí chèn: duyệt từ đầu đến khi gặp mã > code → O(n) phép so sánh (xấu nhất chèn cuối).
- Chèn vào list Python: `list.insert(pos, item)` → dịch chuyển n-pos phần tử → O(n) phép gán.
- Tổng: **O(n)** bước.

**Vì sao chức năng 4 chỉ cần bộ nhớ phụ O(1)?**
- `baggage_stats` chỉ dùng 2 biến cục bộ: `total_kg` (int) và `over_limit` (int).
- Duyệt 1 lần qua danh sách, cộng dồn trực tiếp vào 2 biến này.
- Không tạo list/array/set/dict phụ nào có kích thước phụ thuộc vào n.
- Bộ nhớ phụ = O(1) hằng số.
