# PHẦN 4: XỬ LÝ CHUỖI KÝ TỰ CHUYÊN SÂU (`STRINGS, SLICING, ENCODING & PARSING`)

## 1. Bản chất Kỹ thuật của Chuỗi (`String Internals`)

### 1.1. Tính Bất biến (`Immutability`) & Lưu trữ Chuỗi ký tự

* Trong Python, `str` là một chuỗi các ký tự Unicode **có thứ tự** và **bất biến (Immutable)**.
* **Không có kiểu `char` riêng lẻ:** Khác với C/C++, Python không có kiểu ký tự đơn; một ký tự `'A'` thực chất là một chuỗi `str` có độ dài bằng `1`.
* **Cấm sửa ký tự tại chỗ:** Viết `s[0] = 'X'` sẽ báo lỗi ngay lập tức (`TypeError: 'str' object does not support item assignment`). Muốn thay đổi nội dung chuỗi, bắt buộc phải tạo một chuỗi mới (qua phép nối, slicing hoặc `.replace()`).

### 1.2. Bốn cách khai báo Chuỗi

* Nháy đơn `'...'` và nháy kép `"..."`: Chức năng y hệt nhau (dùng nháy kép khi bên trong chuỗi có dấu nháy đơn như `"Sensor's data"` và ngược lại).
* Ba dấu nháy `"""..."""` hoặc `'''...'''`: Chuỗi nhiều dòng (Multiline String) — giữ nguyên toàn bộ dấu xuống dòng và khoảng trắng bên trong (cũng được dùng làm `Docstring` giải thích chức năng ngay dưới dòng khai báo hàm/class).
* Tiền tố đặc biệt đặt trước dấu nháy:
* `f"..."` (**f-string**): Định dạng và nhúng biểu thức trực tiếp.
* `r"..."` (**Raw string**): Giữ nguyên mọi ký tự, vô hiệu hóa ký tự thoát `\`.
* `b"..."` (**Bytes literal**): Chuỗi byte nhị phân thô (dùng khi truyền nhận dữ liệu qua cổng Serial/UART, Socket, file nhị phân).



---

## 2. Chỉ số (`Indexing`) & Cắt lát Nâng cao (`Slicing`)

### 2.1. Hệ tọa độ 2 chiều của Chuỗi

Cho chuỗi `s = "EDGE_AI_2026"` (độ dài `12`):

* **Chỉ số dương (từ trái sang phải):** `0` (`'E'`), `1` (`'D'`), ..., `11` (`'6'`).
* **Chỉ số âm (từ phải sang trái):** `-1` (`'6'`), `-2` (`'2'`), ..., `-12` (`'E'`).

### 2.2. Cú pháp Slicing Toàn diện: `s[start : stop : step]`

* Lấy các ký tự từ vị trí `start` đến **`stop - 1`**, với bước nhảy `step`.
* **Đặc tính an toàn của Slicing:** Khác với indexing (`s[99]` gây lỗi `IndexError`), slicing **không bao giờ báo lỗi tràn chỉ số** — nếu `stop` vượt quá độ dài chuỗi, Python tự động lấy đến ký tự cuối cùng.

```python
packet = "TEMP:85.42C_OK"

# 1. Cắt cơ bản
header = packet[0:4]        # "TEMP" (từ 0 đến 3)
header_short = packet[:4]   # "TEMP" (bỏ trống start mặc định là 0)
status = packet[-2:]        # "OK" (lấy 2 ký tự cuối cùng)
middle = packet[5:10]       # "85.42"

# 2. Bước nhảy (step)
even_chars = packet[::2]    # Lấy các ký tự ở vị trí chẵn: "TM:54C_K"

# 3. Đảo ngược chuỗi siêu tốc (step = -1)
reversed_str = packet[::-1] # "KO_C24.58:PMET"

# 4. Đối tượng slice() đặt tên tường minh (Clean Code khi cắt nhiều gói tin giống nhau)
TEMP_SLICE = slice(5, 10)
print(packet[TEMP_SLICE])   # "85.42"

```

---

## 3. Toàn bộ Bộ Phương thức Xử lý Chuỗi Chuẩn Kỹ sư (`String Methods`)

*Lưu ý quan trọng: Mọi phương thức dưới đây đều **trả về một chuỗi mới** và **không làm thay đổi chuỗi gốc**.*

### 3.1. Nhóm Làm sạch & Cắt tỉa (`Cleaning & Trimming`)

Cực kỳ quan trọng khi đọc dữ liệu thô từ cảm biến hoặc file text (thường dính ký tự xuống dòng `\r\n` hoặc khoảng trắng thừa):

* `s.strip(chars)`: Xóa khoảng trắng (`' '`, `\t`, `\n`, `\r`) ở **cả hai đầu** chuỗi. Nếu truyền `chars` (ví dụ `s.strip("#*")`), nó xóa mọi ký tự thuộc tập đó ở hai đầu.
* `s.lstrip()` / `s.rstrip()`: Chỉ xóa bên trái (đầu chuỗi) hoặc bên phải (cuối chuỗi).
* `s.removeprefix("TEMP:")` / `s.removesuffix("_OK")` *(Python 3.9+)*: Xóa chính xác tiền tố hoặc hậu tố nếu có (an toàn hơn `.strip()` vì `.strip()` xóa từng ký tự riêng lẻ có thể ăn lẹm vào dữ liệu).

```python
raw = "   \tTEMP:85.42C\r\n  "
clean = raw.strip()                         # "TEMP:85.42C"
val_str = clean.removeprefix("TEMP:").removesuffix("C") # "85.42"

```

### 3.2. Nhóm Tách & Ghép Chuỗi (`Splitting & Joining`)

* `s.split(sep=None, maxsplit=-1)`: Cắt chuỗi thành một **`list` các chuỗi con** dựa trên ký tự phân cách `sep`.
* Nếu không truyền `sep` (`s.split()`): Tự động cắt theo **mọi khoảng trắng liên tiếp** và loại bỏ chuỗi rỗng.
* Nếu truyền `sep` (`"a,,b".split(",")`): Cắt chính xác tại từng dấu phẩy $\rightarrow$ `['a', '', 'b']`.
* Tham số `maxsplit`: Giới hạn số lần cắt từ trái sang (`"KEY:VAL:EXTRA".split(":", 1)` $\rightarrow$ `['KEY', 'VAL:EXTRA']`).


* `s.rsplit(sep, maxsplit)`: Cắt từ bên phải sang trái.
* `s.splitlines()`: Cắt chuỗi nhiều dòng thành `list` từng dòng (tự động xử lý cả `\n` của Linux lẫn `\r\n` của Windows).
* `sep.join(iterable)`: **Ghép các phần tử chuỗi** trong một `list`/`tuple` thành 1 chuỗi duy nhất, ngăn cách bởi `sep`.
* *Lưu ý:* Toàn bộ phần tử bên trong `iterable` bắt buộc phải là kiểu `str` (nếu lẫn `int`/`float` sẽ báo `TypeError`).



```python
# Tách gói tin CSV từ cảm biến
csv_line = "S1,45.2,88.0,OK"
parts = csv_line.split(",")         # ['S1', '45.2', '88.0', 'OK']

# Ghép lại bằng dấu gạch ngang
report = " | ".join(parts)          # "S1 | 45.2 | 88.0 | OK"

```

### 3.3. Nhóm Tìm kiếm & Thay thế (`Searching & Replacing`)

* `s.find(sub, start, end)`: Trả về **chỉ số đầu tiên** tìm thấy `sub` từ trái sang. Nếu **không tìm thấy, trả về `-1**` (an toàn, không sập chương trình). `s.rfind()` tìm từ phải sang.
* `s.index(sub, start, end)`: Giống `.find()`, nhưng nếu không tìm thấy sẽ **báo lỗi `ValueError**`.
* `s.count(sub)`: Đếm số lần xuất hiện không chồng lấn của `sub` trong `s`.
* `s.startswith(prefix)` / `s.endswith(suffix)`: Trả về `True`/`False`. Có thể truyền vào một `tuple` các trường hợp cần kiểm tra:
```python
filename = "sensor_log_2026.csv"
if filename.endswith((".csv", ".txt", ".json")):
    print("Dinh dang file hop le")

```


* `s.replace(old, new, count=-1)`: Thay thế toàn bộ chuỗi con `old` bằng `new` (hoặc giới hạn số lần thay bằng `count`).

### 3.4. Nhóm Biến đổi Chữ hoa / Chữ thường (`Case Conversion`)

* `s.lower()`: Chuyển toàn bộ sang chữ thường (luôn dùng để chuẩn hóa chuỗi trước khi so sánh không phân biệt hoa thường: `cmd.strip().lower() == "exit"`).
* `s.upper()`: Chuyển toàn bộ sang chữ HOA.
* `s.title()`: Viết hoa chữ cái đầu mỗi từ (`"edge ai system"` $\rightarrow$ `"Edge Ai System"`).
* `s.capitalize()`: Chỉ viết hoa chữ cái đầu tiên của cả chuỗi.
* `s.swapcase()`: Đảo ngược hoa thành thường và thường thành hoa.

### 3.5. Nhóm Kiểm tra Đặc tính Chuỗi (`Validation Methods` — Trả về `bool`)

* `s.isdigit()`: Tất cả ký tự là chữ số (`"123"` $\rightarrow$ `True`, `"-123"` hoặc `"12.5"` $\rightarrow$ `False`).
* `s.isalpha()`: Tất cả ký tự là chữ cái (`"Sensor"` $\rightarrow$ `True`, `"S1"` $\rightarrow$ `False`).
* `s.isalnum()`: Chỉ gồm chữ cái và chữ số, không có dấu cách hay ký tự đặc biệt (`"Sensor01"` $\rightarrow$ `True`).
* `s.isspace()`: Chuỗi chỉ toàn khoảng trắng (`" \t\n"` $\rightarrow$ `True`).
* `s.isupper()` / `s.islower()`: Kiểm tra toàn bộ chữ cái đang viết hoa hoặc viết thường.

### 3.6. Nhóm Căn chỉnh & Đệm ký tự (`Alignment & Padding`)

* `s.zfill(width)`: Đệm các số `'0'` vào bên trái cho đủ độ dài `width` (giữ nguyên dấu `-` ở đầu nếu là số âm): `"42".zfill(5)` $\rightarrow$ `"00042"`.
* `s.ljust(width, fillchar)` / `s.rjust(width, fillchar)` / `s.center(width, fillchar)`: Căn trái, phải, giữa và lấp đầy khoảng trống bằng `fillchar`.

---

## 4. Mã hóa Ký tự: `str` (Unicode) vs `bytes` (UTF-8 / ASCII)

Đây là kiến thức **sống còn** khi lập trình giao tiếp phần cứng (UART/Serial với ESP32/STM32), gửi nhận gói tin mạng (MQTT/TCP) hoặc đọc file đa ngôn ngữ:

* **`str` (Chuỗi văn bản):** Lưu trữ các ký tự trừu tượng theo chuẩn **Unicode** (hỗ trợ mọi ngôn ngữ, tiếng Việt có dấu, ký hiệu toán học). Máy tính không thể truyền trực tiếp `str` qua dây cáp mạng hay cổng Serial.
* **`bytes` (Chuỗi byte thô):** Là một dãy các số nguyên từ `0` đến `255` (mỗi số là 1 byte — 8 bit) thực sự chạy trên đường truyền vật lý.
* **Hai chiều chuyển đổi bắt buộc:**
* **Mã hóa (`str` $\rightarrow$ `bytes`) bằng `.encode(encoding='utf-8')`:** Biến văn bản thành mảng byte để gửi đi.
* **Giải mã (`bytes` $\rightarrow$ `str`) bằng `.decode(encoding='utf-8')`:** Biến mảng byte nhận từ cảm biến/mạng thành chuỗi văn bản đọc được.



```python
# 1. Gửi lệnh từ Python xuống mạch ESP32 qua Serial
command_str = "SET_TEMP:75.5\n"
raw_bytes = command_str.encode("utf-8")     # Kiểu bytes: b'SET_TEMP:75.5\n'

# 2. Nhận dữ liệu bytes từ mạch ESP32 gửi lên
incoming_bytes = b"TEMP:75.5;STATUS:OK\r\n"
decoded_str = incoming_bytes.decode("utf-8").strip() # Kiểu str: "TEMP:75.5;STATUS:OK"

# Bẫy lỗi: Nếu nhận bytes rác từ nhiễu đường truyền, dùng errors="ignore" hoặc "replace" để không bị sập UnicodeDecodeError
noisy_bytes = b"TEMP:80.1\xff\xfe"
safe_str = noisy_bytes.decode("utf-8", errors="ignore") # "TEMP:80.1"

```

---

## 5. Kỹ thuật Bóc tách Gói tin Thô Thực chiến (`Data Parsing Pattern`)

Trong hệ thống Industrial Edge AI, dữ liệu cảm biến gửi lên thường là một chuỗi thô có cấu trúc như:
`"ID=TEMP_01;VAL=86.75;UNIT=C;ERR=0"`

Cách bóc tách sạch sẽ thành `Dictionary` bằng các phương thức chuỗi đã học:

```python
raw_packet = "  ID=TEMP_01;VAL=86.75;UNIT=C;ERR=0\r\n"

# Bước 1: Làm sạch hai đầu và cắt theo dấu chấm phẩy ';'
fields = raw_packet.strip().split(";")
# fields = ['ID=TEMP_01', 'VAL=86.75', 'UNIT=C', 'ERR=0']

# Bước 2: Tách từng cặp key=value và nạp vào Dictionary
parsed_data = {}
for field in fields:
    if "=" in field:
        key, value = field.split("=", 1)
        parsed_data[key.strip()] = value.strip()

# Bước 3: Ép kiểu các trường số học để tính toán
parsed_data["VAL"] = float(parsed_data["VAL"])
parsed_data["ERR"] = int(parsed_data["ERR"])

print(parsed_data)
# Kết quả: {'ID': 'TEMP_01', 'VAL': 86.75, 'UNIT': 'C', 'ERR': 0}

```

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part04_strings_and_text_processing.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 04 strings, slicing, encoding and parsing" && git push

```
