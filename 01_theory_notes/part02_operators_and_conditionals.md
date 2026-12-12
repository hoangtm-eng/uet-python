# PHẦN 2: TOÁN TỬ TOÀN DIỆN, LOGIC NHỊ PHÂN & CẤU TRÚC RẼ NHÁNH CHUYÊN SÂU

## 1. Hệ thống 7 Nhóm Toán tử Trong Python (`Operators`)

### 1.1. Toán tử Số học (`Arithmetic Operators`) & Cơ chế Chia số âm

Python cung cấp 7 toán tử số học cơ bản:

* `+` (Cộng), `-` (Trừ), `*` (Nhân), `**` (Lũy thừa — kết hợp từ phải sang trái: `2 ** 3 ** 2` $= 2^{(3^2)} = 2^9 = 512$).
* `/` (**True Division**): Luôn luôn trả về kiểu `float`, kể cả khi chia hết (`10 / 2` $\rightarrow$ `5.0`).
* `//` (**Floor Division — Chia làm tròn xuống $\lfloor a/b \rfloor$**):
* **Bẫy kỹ thuật với số âm:** `//` không phải là cắt bỏ phần thập phân (như C/C++), mà là **làm tròn xuống số nguyên nhỏ hơn hoặc bằng kết quả thực** trên trục số!
* `7 // 2` $= 3$ (vì $3.5$ làm tròn xuống là $3$).
* `-7 // 2` $= -4$ (vì $-3.5$ trên trục số làm tròn xuống số nhỏ hơn là $-4$, **không phải** $-3$).


* `%` (**Modulo — Chia lấy phần dư**):
* Python luôn duy trì đồng nhất thức toán học: `a == (a // b) * b + (a % b)`.
* Kết quả của `a % b` luôn cùng dấu với số chia `b`: `-7 % 2` $= 1$ (vì $-7 = (-4) \times 2 + 1$).


* **Hàm tích hợp tính đồng thời thương và dư `divmod(a, b)`:** Trả về tuple `(a // b, a % b)` chỉ trong 1 phép tính phần cứng (nhanh hơn gọi `//` và `%` riêng lẻ):
```python
minutes, seconds = divmod(135, 60) # minutes = 2, seconds = 15

```



### 1.2. Toán tử Gán & Toán tử Hải mã (`Assignment & Walrus Operator :=`)

* **Gán rút gọn (Augmented Assignment):** `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`, `&=`, `|=`, `^=`, `>>=`, `<<=`.
* *Lưu ý bộ nhớ:* Với kiểu `Immutable` (`int`, `str`), `x += 1` tạo đối tượng mới. Với kiểu `Mutable` (`list`), `lst += [4]` sửa trực tiếp tại chỗ (giống `.extend()`), giữ nguyên địa chỉ `id(lst)`.


* **Toán tử Hải mã `:=` (Assignment Expression / Walrus Operator — Python 3.8+):**
* Cho phép **vừa gán giá trị cho biến, vừa trả về chính giá trị đó** ngay bên trong biểu thức `if` hoặc `while` (tránh lặp lại lời gọi hàm tốn tài nguyên).


```python
# Thay vì gọi len(data) 2 lần:
data = [10, 20, 30, 40, 50]
if (n := len(data)) > 3:
    print(f"Du lieu hop le voi {n} phan tu")

```



### 1.3. Toán tử So sánh (`Comparison Operators`) & So sánh Chuỗi (Chained Comparisons)

* Các toán tử: `==`, `!=`, `>`, `<`, `>=`, `<=`.
* **So sánh bắc cầu (Chained Comparisons):** Python cho phép viết biểu thức toán học tự nhiên mà không cần dùng `and`:
```python
temp = 45.0
# Tương đương với: (20.0 <= temp) and (temp <= 80.0)
if 20.0 <= temp <= 80.0:
    print("Nhiet do trong nguong an toan")

```


* **So sánh chuỗi ký tự (`str`):** So sánh từng ký tự từ trái sang phải theo **bảng mã Unicode (ASCII)**: `'A'` (`65`) < `'Z'` (`90`) < `'a'` (`97`) < `'z'` (`122`). Hàm `ord('A')` trả về mã số `65`, hàm `chr(65)` trả về `'A'`.

### 1.4. Toán tử Logic (`Logical Operators`) & Cơ chế Đoản mạch (`Short-Circuit Evaluation`)

* Python có 3 toán tử logic: `not` (độ ưu tiên cao nhất) $\rightarrow$ `and` $\rightarrow$ `or` (độ ưu tiên thấp nhất).
* **Bản chất trả về giá trị (Không chỉ trả về `True`/`False`!):**
* `A and B`: Nếu `A` là Falsy, trả về ngay `A` (không thèm chạy `B`). Nếu `A` là Truthy, trả về `B`.
* `A or B`: Nếu `A` là Truthy, trả về ngay `A` (không thèm chạy `B`). Nếu `A` là Falsy, trả về `B`.


* **Ứng dụng kỹ thuật của Short-Circuiting:**
```python
# 1. Đặt giá trị mặc định an toàn nếu dữ liệu đầu vào rỗng hoặc None
raw_name = ""
sensor_name = raw_name or "DEFAULT_SENSOR"  # Kết quả: "DEFAULT_SENSOR"

# 2. Bảo vệ chống lỗi chia cho 0 hoặc lỗi truy cập None (Guard Pattern)
count = 0
total = 100
# Vì count != 0 là False, Python dừng ngay lập tức, không chạy phép chia total / count
avg = (count != 0) and (total / count)      # Kết quả: False (không bị sập chương trình)

```



### 1.5. Toán tử Định danh (`Identity Operators: is, is not`)

* Kiểm tra hai biến có cùng trỏ về **một vùng nhớ vật lý** hay không (`id(a) == id(b)`).
* **Quy tắc dùng duy nhất trong thực tế:** Chỉ dùng `is` và `is not` khi so sánh với các singleton hệ thống: `None`, `True`, `False` (ví dụ: `if sensor_data is None:`). Tuyệt đối không dùng `is` để so sánh số nguyên hoặc chuỗi ký tự.

### 1.6. Toán tử Thành viên (`Membership Operators: in, not in`)

* Kiểm tra một phần tử có nằm trong một cấu trúc chứa (`str`, `list`, `tuple`, `dict`, `set`) hay không.
* **Hiệu năng (Big-O):**
* Trên `list` / `tuple`: Python phải dò tuần tự từ đầu đến cuối — độ phức tạp $O(n)$ (chậm nếu danh sách có 1 triệu phần tử).
* Trên `set` / `dict`: Python tra bảng băm ngay lập tức — độ phức tạp $O(1)$ (siêu tốc).
* Trên `dict`: Toán tử `x in my_dict` **chỉ tìm trong danh sách các `key**`, không tìm trong `value` (muốn tìm trong `value` phải viết `x in my_dict.values()`).



### 1.7. Toán tử Thao tác Bit (`Bitwise Operators`) — Vũ khí Lập trình Nhúng & Phần cứng

Khi làm việc với vi điều khiển (ESP32/STM32), thanh ghi phần cứng, giao thức truyền thông cảm biến (I2C, SPI, UART) hoặc xử lý ảnh nhị phân, dữ liệu được đóng gói từng bit `0` và `1`:

| Toán tử | Tên gọi | Cơ chế hoạt động trên từng bit | Ví dụ (`a = 5` [`0101`], `b = 3` [`0011`]) |
| --- | --- | --- | --- |
| `&` | Bitwise AND | Trả về `1` chỉ khi **cả 2 bit** đều là `1` | `5 & 3` $\rightarrow$ `0001` (`1`) |
| `|` | Bitwise OR | Trả về `1` khi **ít nhất 1 bit** là `1` | `5 | 3` $\rightarrow$ `0111` (`7`) |
| `^` | Bitwise XOR | Trả về `1` khi **2 bit khác nhau** | `5 ^ 3` $\rightarrow$ `0110` (`6`) |
| `~` | Bitwise NOT | Đảo ngược toàn bộ bit (`~x == -x - 1`) | `~5` $\rightarrow$ `-6` |
| `<<` | Left Shift | Dịch trái $n$ bit (tương đương nhân $2^n$) | `5 << 1` $\rightarrow$ `1010` (`10`) |
| `>>` | Right Shift | Dịch phải $n$ bit (tương đương chia nguyên $2^n$) | `5 >> 1` $\rightarrow$ `0010` (`2`) |

**4 Phép thao tác thanh ghi kinh điển trong Nhúng/Edge AI:**

```python
register = 0b0000_1010  # Thanh ghi 8-bit giả lập trạng thái chân GPIO

# 1. Bật bit thứ n (Set bit - dùng OR với mặt nạ 1 << n)
register |= (1 << 0)    # Bật bit 0 -> 0b0000_1011

# 2. Tắt bit thứ n (Clear bit - dùng AND với đảo của 1 << n)
register &= ~(1 << 1)   # Tắt bit 1 -> 0b0000_1001

# 3. Đảo trạng thái bit thứ n (Toggle bit - dùng XOR với 1 << n)
register ^= (1 << 3)    # Đảo bit 3 -> 0b0000_0001

# 4. Kiểm tra bit thứ n đang bật hay tắt (Read bit)
is_bit0_on = bool(register & (1 << 0)) # True

```

---

## 2. Bảng Thứ tự Ưu tiên Toán tử (`Operator Precedence`)

Thứ tự thực hiện từ **cao nhất xuống thấp nhất** (các toán tử cùng hàng có độ ưu tiên ngang nhau, tính từ trái sang phải, trừ lũy thừa `**`):

1. `()` — Ngoặc đơn (Luôn ưu tiên cao nhất — **luôn dùng ngoặc đơn để làm rõ ý đồ thay vì bắt người đọc tự nhớ bảng ưu tiên**).
2. `**` — Lũy thừa.
3. `+x`, `-x`, `~x` — Toán tử một ngôi (dấu dương, dấu âm, đảo bit).
4. `*`, `@` (nhân ma trận), `/`, `//`, `%` — Nhân, chia, chia nguyên, chia dư.
5. `+`, `-` — Cộng, trừ.
6. `<<`, `>>` — Dịch bit.
7. `&` — Bitwise AND.
8. `^` — Bitwise XOR.
9. `|` — Bitwise OR.
10. `==`, `!=`, `>`, `>=`, `<`, `<=`, `is`, `is not`, `in`, `not in` — So sánh, định danh, thành viên.
11. `not` — Phủ định logic.
12. `and` — Logic VÀ.
13. `or` — Logic HOẶC.
14. `:=` — Toán tử Hải mã (Walrus).

**Bẫy ưu tiên kinh điển:** Toán tử Bitwise (`&`, `|`) có độ ưu tiên **cao hơn** toán tử so sánh (`==`, `>`).

* Viết `flags & 0b0001 == 1` sẽ bị Python hiểu nhầm thành `flags & (0b0001 == 1)`.
* **Bắt buộc đóng ngoặc:** `(flags & 0b0001) == 1`.

---

## 3. Cấu trúc Rẽ nhánh Chuyên sâu (`Conditional Statements`)

### 3.1. Khối lệnh `if / elif / else` & Các mẫu thiết kế chuẩn

* **Luật thụt lề (Indentation):** Bắt buộc 4 dấu cách (PEP 8). Không trộn lẫn dấu Tab và dấu cách trong cùng một file (`TabError`).
* **Kỹ thuật Guard Clauses (Rẽ nhánh bảo vệ sớm — Giảm lồng nhau):**
* Tránh viết `if` lồng nhau 4–5 tầng (Arrow Anti-Pattern) gây khó đọc và dễ sai logic. Hãy kiểm tra các điều kiện lỗi/không hợp lệ trước để loại trừ sớm.



```python
# CÁCH VIẾT RỐI (Nested If - Không nên dùng):
def process_sensor(sensor):
    if sensor is not None:
        if sensor["is_active"]:
            if sensor["temp"] > 80:
                print("ALARM!")

# CÁCH VIẾT CHUẨN KỸ SƯ (Guard Clauses - Phẳng, sạch):
def process_sensor_clean(sensor):
    if sensor is None:
        return
    if not sensor["is_active"]:
        return
    if sensor["temp"] > 80:
        print("ALARM!")

```

### 3.2. Toán tử Ba ngôi (`Ternary Conditional Expression`)

Cú pháp rút gọn một khối `if-else` đơn giản thành 1 dòng biểu thức:
`<gia_tri_neu_dung> if <dieu_kien> else <gia_tri_neu_sai>`

```python
temp = 85.0
status = "OVERHEAT" if temp > 80.0 else "NORMAL"

```

* *Quy tắc sử dụng:* Chỉ dùng toán tử 3 ngôi cho các phép gán ngắn gọn trên 1 dòng. Tuyệt đối không lồng nhiều toán tử 3 ngôi vào nhau.

### 3.3. Khối lệnh trống `pass`

* Trong Python, thân khối `if`, `for`, `def`, `class` không được phép để trống (sẽ gây lỗi `IndentationError`).
* Dùng từ khóa `pass` làm chỗ giữ chỗ (placeholder) khi đang phác thảo khung chương trình chưa kịp viết logic chi tiết:
```python
if temp > 100:
    pass # TODO: Tích hợp còi báo động phần cứng sau

```



### 3.4. Cấu trúc Khớp mẫu Hiện đại `match - case` (Structural Pattern Matching — Python 3.10+)

Mạnh hơn nhiều so với `switch-case` trong C/C++: không cần `break` ở cuối mỗi nhánh, hỗ trợ gom nhiều điều kiện bằng `|`, kèm điều kiện phụ `if` (Guard), và bóc tách trực tiếp cấu trúc `List` hoặc `Dictionary` (cực kỳ lợi hại khi giải mã gói tin cảm biến/API):

```python
command = {"action": "SET_SPEED", "motor_id": 2, "rpm": 3500}

match command:
    case {"action": "STOP"}:
        print("Dung khan cap toan bo dong co!")
    
    case {"action": "SET_SPEED", "motor_id": m_id, "rpm": speed} if speed > 3000:
        print(f"Canh bao: Dong co {m_id} chay toc do cao ({speed} RPM)")
    
    case {"action": "SET_SPEED", "motor_id": m_id, "rpm": speed}:
        print(f"Dat toc do dong co {m_id} thanh {speed} RPM")
    
    case _:  # Dấu gạch dưới _ đóng vai trò nhánh mặc định (default) khi không khớp mẫu nào
        print("Lenh khong hop le!")

```

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part02_operators_and_conditionals.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 02 operators, bitwise logic and conditionals" && git push

```
