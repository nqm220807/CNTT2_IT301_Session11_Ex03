# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn `choice` (`str`: `"1"`, `"2"`, `"3"`, `"4"`) | Điều hướng tới chức năng tương ứng | **Bẫy 5** (nhập sai như `"x"`, `""`, `"5"`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và tiếp tục vòng lặp |
| 1. Xem các mẫu in | Không nhập thêm | In danh sách đánh số từ 1: `<stt>. <nội dung mẫu>` (gồm 3 mẫu khởi tạo từ `make_templates()` và các mẫu mới thêm) | Không có mẫu nào: `Chưa có mẫu in nào.` |
| 2. Thêm mẫu in | Chuỗi mẫu in `raw_text` (`str`) | Chuẩn hóa bằng `clean(raw_text)`, kiểm tra hợp lệ, thêm vào cuối danh sách và in: `Đã thêm mẫu <so_luong>.` | **Bẫy 1** (`([)]`): `Lỗi: Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`<br>**Bẫy 2** (nháy kép chưa đóng, vd `Lời cảm ơn "hẹn gặp lại`): `Lỗi: Vị trí 12: dấu nháy kép chưa được đóng` (còn `"{" "}"` hợp lệ và được thêm)<br>**Bẫy 3** (`a)(`): `Lỗi: Vị trí 2: dấu ')' không có dấu mở`<br>**Bẫy 4** (`{[(`): `Lỗi: Vị trí 3: dấu '(' chưa được đóng`<br>**Bẫy 5** (rỗng, chỉ khoảng trắng hoặc dài > 200 ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| 3. Kiểm tra một mẫu — Chế độ 1 (Chỉ báo đúng/sai) | `check_mode` = `"1"` (`str`), chuỗi mẫu `raw_text` (`str`) | `Hợp lệ` (ví dụ `"(in nguyên văn" [ma_km]`, `"{" "}"`) | **Bẫy 1, 2 (nháy kép chưa đóng), 3, 4**: `Không hợp lệ`<br>**Bẫy 5** (mẫu rỗng / > 200 ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`<br>**Bẫy 5** (menu phụ nhập sai như `"x"`): `Lựa chọn không hợp lệ.` (quay về menu chính, không hỏi nhập mẫu) |
| 3. Kiểm tra một mẫu — Chế độ 2 (Chi tiết lỗi) | `check_mode` = `"2"` (`str`), chuỗi mẫu `raw_text` (`str`) | `Hợp lệ` | **Bẫy 1** (`([)]`): `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`<br>**Bẫy 2** (nháy kép chưa đóng): `Vị trí <q>: dấu nháy kép chưa được đóng`<br>**Bẫy 3** (`a)(`): `Vị trí 2: dấu ')' không có dấu mở`<br>**Bẫy 4** (`{[(`): `Vị trí 3: dấu '(' chưa được đóng`<br>**Bẫy 5** (mẫu rỗng / > 200 ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| 4. Thoát | `choice` = `"4"` (`str`) | `Đã lưu các mẫu in. Tạm biệt!` rồi kết thúc chương trình | Không có lỗi; nếu gặp EOF thì thoát vòng lặp an toàn không phát sinh traceback |

## 2. Luồng chương trình

### 2.1. Luồng điều khiển chính (`main.py`)

```text
Khởi tạo templates = make_templates()
Lặp vô hạn:
    Gọi show_menu()
    Đọc choice = input("Chọn chức năng (1-4): ").strip() (nếu EOFError thì thoát vòng lặp)
    Nếu choice == "1":
        In từng mẫu trong templates đánh số từ 1
    Ngược lại nếu choice == "2":
        Đọc raw_text = input("Mẫu in: ")
        Thử gọi add_template(templates, raw_text):
            Thành công -> in "Đã thêm mẫu <len(templates)>."
            Bắt ValueError as err -> in "Lỗi: <err>"
    Ngược lại nếu choice == "3":
        In "1. Chỉ báo đúng/sai  2. Chi tiết lỗi"
        Đọc check_mode = input("Chọn cách kiểm tra: ").strip()
        Nếu check_mode không thuộc {"1", "2"}:
            In "Lựa chọn không hợp lệ."
            Quay lại đầu vòng lặp
        Đọc raw_text = input("Mẫu in: ")
        Thử chuẩn hóa cleaned_text = clean(raw_text):
            Bắt ValueError as err -> in "Lỗi: <err>" và quay lại đầu vòng lặp
        Nếu check_mode == "1":
            In "Hợp lệ" nếu is_balanced(cleaned_text) ngược lại in "Không hợp lệ"
        Ngược lại (check_mode == "2"):
            err = check_template(cleaned_text)
            In "Hợp lệ" nếu err is None ngược lại in err
    Ngược lại nếu choice == "4":
        In "Đã lưu các mẫu in. Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

### 2.2. Mã giả thuật toán `check_template(text)` (`mau_in.py`)

```text
Hàm check_template(text):
    Khởi tạo bracket_stack = LinkedStack()
    open_brackets = {'(', '[', '{'}
    in_quote = False
    quote_pos = 0

    Với mỗi (pos, ch) trong enumerate(text, bắt đầu từ 1):
        Nếu ch == '"':
            Nếu in_quote == True:
                in_quote = False
                quote_pos = 0
            Ngược lại:
                in_quote = True
                quote_pos = pos
            Tiếp tục ký tự tiếp theo

        Nếu in_quote == True:
            Tiếp tục ký tự tiếp theo   // bỏ qua mọi ngoặc trong nháy kép

        Nếu ch thuộc open_brackets:
            bracket_stack.push((ch, pos))
        Ngược lại nếu ch thuộc PAIRS (tức ')', ']', '}'):
            Nếu bracket_stack.is_empty():
                Trả về "Vị trí <pos>: dấu '<ch>' không có dấu mở"
            (open_char, open_pos) = bracket_stack.pop()
            Nếu open_char != PAIRS[ch]:
                Trả về "Vị trí <pos>: dấu '<ch>' không khớp với '<open_char>' ở vị trí <open_pos>"

    Nếu in_quote == True:
        Trả về "Vị trí <quote_pos>: dấu nháy kép chưa được đóng"

    Nếu không bracket_stack.is_empty():
        (open_char, open_pos) = bracket_stack.peek()
        Trả về "Vị trí <open_pos>: dấu '<open_char>' chưa được đóng"

    Trả về None
```

## 3. Chạy tay check_template

Quy ước: vị trí ký tự đếm từ 1; mỗi phần tử trong ngăn xếp là cặp `(ngoặc_mở, vị_trí)`. Các ký tự thường không phải ngoặc và không phải nháy kép không làm thay đổi ngăn xếp.

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (vị trí 6) | `[('(', 6)]` | Đẩy `('(', 6)` lên đỉnh ngăn xếp |
| `Giảm (10%]` | `]` (vị trí 10) | `[]` (sau khi `pop` `('(', 6)`) | `PAIRS[']']` là `'['` khác `'('` -> **Dừng**, trả về `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6` |
| `([)]` | `(` (vị trí 1) | `[('(', 1)]` | Đẩy `('(', 1)` lên đỉnh ngăn xếp |
| `([)]` | `[` (vị trí 2) | `[('(', 1), ('[', 2)]` | Đẩy `('[', 2)` lên đỉnh ngăn xếp |
| `([)]` | `)` (vị trí 3) | `[('(', 1)]` (sau khi `pop` `('[', 2)`) | `PAIRS[')']` là `'('` khác `'['` -> **Dừng ngay tại lỗi đầu tiên** (không xét `]` ở vị trí 4), trả về `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |

## 4. Big-O, bộ nhớ

### 4.1. Vì sao chỉ đếm số ngoặc là không đủ?
- **Bỏ sót sai thứ tự lồng nhau (LIFO):** Chuỗi `([)]` có 1 dấu `(`, 1 dấu `)`, 1 dấu `[`, 1 dấu `]` — số ngoặc mở bằng số ngoặc đóng ở từng loại, nhưng ngoặc `[` mở sau `(` lại chưa được đóng trước khi gặp `)`. Bộ đếm không thể phát hiện lỗi này.
- **Bỏ sót sai thứ tự đóng trước mở:** Chuỗi `)(` có tổng mở bằng tổng đóng, hoặc chuỗi `a)(` xuất hiện ngoặc đóng trước khi có ngoặc mở; chỉ đếm tổng số ngoặc không phân biệt được chiều xuất hiện.
- **Không định vị được lỗi chi tiết:** Đếm số lượng không lưu lại lịch sử các ngoặc mở đang chờ đóng kèm **vị trí** tương ứng, nên không thể chỉ ra lỗi đầu tiên ở vị trí nào và không khớp với ngoặc mở ở vị trí nào. Ngăn xếp `LinkedStack` theo cơ chế LIFO giải quyết triệt để vì đỉnh ngăn xếp luôn là ngoặc mở gần nhất đang chờ đóng.

### 4.2. Độ phức tạp thời gian (Big-O) theo độ dài mẫu $n$
- Các thao tác của `LinkedStack` (`push`, `pop`, `peek`, `is_empty`, `size`): tất cả đều là $O(1)$ vì chỉ thao tác trực tiếp trên con trỏ `head` và thuộc tính `_size`, không duyệt danh sách.
- Hàm `check_template(text)` với chuỗi dài $n$ ký tự:
  - Vòng lặp duyệt từng ký tự từ trái sang phải tối đa $n$ bước.
  - Ở mỗi ký tự, các thao tác kiểm tra thuộc tập `open_brackets` / từ điển `PAIRS` và `push` / `pop` / `is_empty` đều tốn $O(1)$.
  - Tổng độ phức tạp thời gian là $O(n)$ (trong trường hợp xấu nhất duyệt hết chuỗi; trường hợp tốt nhất dừng sớm ngay ở vị trí đầu tiên là $O(1)$).
- Hàm `is_balanced(text)` gọi `check_template(text)`: $O(n)$.
- Hàm `clean(text)` và `add_template(templates, text)`: $O(n)$.

### 4.3. Độ phức tạp không gian và khi nào bộ nhớ ngăn xếp nhiều nhất?
- **Độ phức tạp không gian:** $O(n)$ trong trường hợp xấu nhất, với mỗi nút `Node` lưu một cặp `(ký_tự_ngoặc, vị_trí)` và con trỏ `next`.
- **Bộ nhớ ngăn xếp nhiều nhất khi nào?** Khi toàn bộ $n$ ký tự của mẫu đều là các dấu ngoặc mở nằm ngoài cặp nháy kép (ví dụ `"((((...((("` hoặc `"{[({[("` liên tiếp không có dấu ngoặc đóng nào). Khi đó không có thao tác `pop()` nào được thực hiện trong suốt quá trình duyệt, ngăn xếp phải giữ đồng thời tất cả $n$ nút `Node`. Với ràng buộc độ dài tối đa sau `clean` là 200 ký tự, ngăn xếp có tối đa 200 phần tử.
- Ngược lại, trong trường hợp tốt nhất (mẫu không có ngoặc mở nào ngoài nháy kép, hoặc các cặp ngoặc mở và đóng liên tiếp nhau như `()[]{}...`), ngăn xếp chỉ tốn $O(1)$ bộ nhớ (0 hoặc 1 nút tại mọi thời điểm).
