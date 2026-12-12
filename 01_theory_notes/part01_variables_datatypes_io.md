# PHẦN 1: BIẾN, HỆ THỐNG KIỂU DỮ LIỆU, ÉP KIỂU & NHẬP/XUẤT CHUYÊN SÂU

## 1. Bản chất Bộ nhớ & Biến trong Python (`Memory Model & Variables`)

### 1.1. Cơ chế Tham chiếu Đối tượng (Object Reference)

* Khác với C/C++ (nơi biến là một ô nhớ cố định trong RAM chứa giá trị), trong Python **mọi thứ đều là Đối tượng (Object)** nằm trên vùng nhớ Heap.
* **Biến (Variable)** chỉ là một **nhãn tên (Name/Label)** trỏ tới địa chỉ của đối tượng đó trong RAM.
* Khi thực hiện phép gán `x = 100`, Python tạo ra một đối tượng số nguyên `100` trong RAM, sau đó dán nhãn `x` trỏ vào địa chỉ của đối tượng `100`.
* Khi gán `y = x`, Python **không copy** số `100` sang ô nhớ mới, mà dán thêm nhãn `y` trỏ cùng vào địa chỉ của `100`.

### 1.2. Hàm kiểm tra danh tính bộ nhớ `id()` và toán tử `is`

* **`id(obj)`**: Trả về địa chỉ định danh duy nhất (số nguyên) của đối tượng trong RAM tại thời điểm chạy.
* **`==` vs `is**`:
* `a == b`: So sánh **giá trị** bên trong hai đối tượng có bằng nhau không.
* `a is b`: So sánh **địa chỉ RAM** (`id(a) == id(b)`), kiểm tra xem hai biến có đang trỏ tới cùng một đối tượng vật lý hay không.


* **Cơ chế tối ưu ngầm (Integer Interning):** Python tự động lưu sẵn (cache) các số nguyên nhỏ từ `-5` đến `256` trong RAM ngay khi khởi động để tiết kiệm bộ nhớ. Vì vậy, hai biến cùng gán số `10` sẽ có chung `id()`, nhưng hai biến tính toán ra số `1000` có thể nằm ở hai địa chỉ khác nhau.

```python
a = 1000
b = int("1000")

print(a == b)       # True (giá trị đều là 1000)
print(a is b)       # False (hai đối tượng khác nhau trong RAM)
print(id(a), id(b)) # Hai địa chỉ bộ nhớ hoàn toàn khác nhau

```

### 1.3. Quy tắc đặt tên chuẩn Kỹ sư (PEP 8) & Từ khóa cấm

* **Bắt buộc về cú pháp:** Chỉ chứa chữ cái (`a-z`, `A-Z`), chữ số (`0-9`) và dấu gạch dưới (`_`). Không bắt đầu bằng chữ số. Phân biệt chữ hoa và chữ thường (`temp` khác `Temp`).
* **Chuẩn đặt tên PEP 8:**
* Biến thường và hàm: `snake_case` (viết thường toàn bộ, nối bằng gạch dưới: `sensor_reading`, `max_threshold`).
* Hằng số (Constant — giá trị quy ước không thay đổi): `UPPER_SNAKE_CASE` (viết hoa toàn bộ: `MAX_VOLTAGE = 24.0`, `PI = 3.14159`).
* Biến tạm không dùng tới giá trị trong vòng lặp: dùng dấu gạch dưới đơn `_` (ví dụ: `for _ in range(5):`).


* **Không đè lên tên hàm có sẵn (Built-in Shadowing):** Tuyệt đối không đặt tên biến là `list`, `dict`, `str`, `int`, `sum`, `max`, `min`, `id`, `type`, `input`, `print`. Nếu gán `sum = 10`, bạn sẽ phá hỏng hàm `sum()` của Python trong toàn bộ file đó.
* **Từ khóa hệ thống (Keywords — Cấm dùng làm tên biến):** `False`, `None`, `True`, `and`, `as`, `assert`, `async`, `await`, `break`, `class`, `continue`, `def`, `del`, `elif`, `else`, `except`, `finally`, `for`, `from`, `global`, `if`, `import`, `in`, `is`, `lambda`, `nonlocal`, `not`, `or`, `pass`, `raise`, `return`, `try`, `while`, `with`, `yield`.

### 1.4. Gán nhiều biến & Hoán đổi giá trị chuẩn Python

```python
# Gán đồng thời nhiều biến (Multiple Assignment)
x, y, z = 10, 20.5, "OK"

# Gán cùng một giá trị cho nhiều biến
min_val = max_val = 0

# Hoán đổi giá trị 2 biến không cần biến tạm (Tuple Unpacking)
a, b = 5, 99
a, b = b, a  # Sau dòng này: a = 99, b = 5

# Xóa nhãn biến khỏi không gian tên hiện tại (Giải phóng tham chiếu)
del x

```

---

## 2. Hệ thống Kiểu dữ liệu Nguyên thủy (`Primitive Data Types`)

Để kiểm tra kiểu dữ liệu thực sự của một đối tượng, dùng `type(obj)` hoặc `isinstance(obj, class_type)` (khuyên dùng `isinstance()` trong code thực tế).

### 2.1. Kiểu Số nguyên (`int`)

* **Độ chính xác vô hạn (Arbitrary Precision):** Khác với C/C++ bị giới hạn 32-bit hay 64-bit (gây lỗi tràn số Integer Overflow), số nguyên `int` trong Python có thể lớn tùy ý, chỉ giới hạn bởi dung lượng RAM máy tính.
* **Các hệ cơ số trong kỹ thuật nhúng & phần cứng:**
* Hệ thập phân (Decimal - Base 10): `val = 255`
* Hệ nhị phân (Binary - Base 2, tiền tố `0b`): `flags = 0b11111111` (bằng `255`)
* Hệ bát phân (Octal - Base 8, tiền tố `0o`): `perm = 0o755` (bằng `493`)
* Hệ thập lục phân (Hexadecimal - Base 16, tiền tố `0x`): `addr = 0xFF` (bằng `255`)


* **Dấu gạch dưới phân tách hàng nghìn:** Giúp đọc số lớn dễ dàng mà không ảnh hưởng giá trị: `baud_rate = 115_200`, `memory_size = 1_000_000`.

### 2.2. Kiểu Số thực dấu phẩy động (`float`)

* Tuân theo chuẩn **IEEE 754 Double Precision (64-bit)**, chính xác khoảng 15–17 chữ số thập phân.
* **Ký hiệu khoa học (Scientific Notation):** Dùng chữ `e` hoặc `E` biểu thị lũy thừa của 10:
* `1e-3` $= 1 \times 10^{-3} = 0.001$
* `2.5e6` $= 2.5 \times 10^6 = 2500000.0$


* **Các giá trị đặc biệt của `float`:**
* Vô cực dương / âm: `float('inf')`, `float('-inf')` (cực kỳ hữu ích khi khởi tạo biến tìm giá trị nhỏ nhất/lớn nhất).
* Không phải số (Not a Number - biểu thị dữ liệu lỗi/rỗng trong cảm biến & AI): `float('nan')`.


* **Bẫy sai số dấu phẩy động (Floating-Point Precision Trap):**
* Trong hệ nhị phân của máy tính, số `0.1` và `0.2` là số thập phân vô hạn tuần hoàn, nên `0.1 + 0.2` cho kết quả `0.30000000000000004`.
* **Quy tắc vàng:** Không bao giờ dùng `==` để so sánh trực tiếp hai số thực kết quả phép tính (`0.1 + 0.2 == 0.3` trả về `False`). Hãy so sánh sai số tuyệt đối (`abs(a - b) < 1e-9`) hoặc dùng thư viện `math.isclose(a, b)`.



### 2.3. Kiểu Số phức (`complex`)

* Dùng trong xử lý tín hiệu số (DSP), biến đổi Fourier (FFT) và kỹ thuật điện: dạng `a + bj` (với `j` là đơn vị ảo $\sqrt{-1}$).
* Truy xuất phần thực và phần ảo: `z = 3 + 4j` $\rightarrow$ `z.real` (`3.0`), `z.imag` (`4.0`), `abs(z)` (mô-đun = `5.0`).

### 2.4. Kiểu Logic (`bool`) & Bản chất Truthy / Falsy

* `bool` thực chất là lớp con (subclass) của `int`, trong đó `True == 1` và `False == 0` (có thể cộng được: `True + True == 2`).
* **Quy tắc Truthy & Falsy (Cực kỳ quan trọng khi viết điều kiện `if`):** Mọi giá trị trong Python đều có thể quy đổi sang đúng/sai.
* **Các giá trị luôn bị coi là `False` (Falsy):**
1. `False`
2. `None`
3. Số `0` dưới mọi hình thức: `0`, `0.0`, `0j`
4. Mọi cấu trúc rỗng: `""` (chuỗi rỗng), `[]` (list rỗng), `()` (tuple rỗng), `{}` (dict rỗng), `set()` (set rỗng).


* **Tất cả các giá trị còn lại đều là `True` (Truthy):** Kể cả số âm (`-1`), chuỗi chứa dấu cách (`" "`), hay danh sách chứa số 0 (`[0]`).



### 2.5. Kiểu Rỗng (`NoneType`)

* Chỉ có một giá trị duy nhất là `None`, đại diện cho sự **vắng mặt của dữ liệu** (khác với số `0` hay chuỗi rỗng `""`).
* **Chuẩn kiểm tra `None`:** Luôn dùng `if x is None:` hoặc `if x is not None:`, không dùng `== None`.

---

## 3. Tính chất Mutability (Khả biến vs Bất biến)

Đây là khái niệm phân tách người mới học với kỹ sư thực thụ:

* **Immutable (Bất biến — Không thể sửa nội dung tại chỗ):** `int`, `float`, `complex`, `bool`, `str`, `tuple`, `NoneType`. Khi bạn viết `x = 5` rồi `x = x + 1`, Python không sửa số `5` thành `6`, mà tạo ra đối tượng `6` ở vùng nhớ mới và dời nhãn `x` sang đó.
* **Mutable (Khả biến — Có thể sửa đổi trực tiếp bên trong vùng nhớ cũ):** `list`, `dict`, `set`. Khi bạn gọi `my_list.append(10)`, địa chỉ `id(my_list)` giữ nguyên, dữ liệu bên trong vùng nhớ đó được mở rộng.

---

## 4. Ép kiểu Tường minh & Ngầm định (`Type Casting`)

### 4.1. Ép kiểu ngầm định (Implicit Conversion)

Python tự động nâng cấp kiểu dữ liệu nhỏ lên kiểu dữ liệu lớn hơn để tránh mất mát thông tin:
`bool` $\rightarrow$ `int` $\rightarrow$ `float` $\rightarrow$ `complex`.
Ví dụ: `5 + 2.0` tự động trở thành `7.0` (`float`).

### 4.2. Ép kiểu tường minh (Explicit Conversion) & Các bẫy lỗi

* **`int(x)`**:
* Từ `float`: Cắt bỏ hoàn toàn phần thập phân hướng về 0 (không làm tròn!): `int(3.99)` $\rightarrow$ `3`, `int(-3.99)` $\rightarrow$ `-3`.
* Từ `str`: Chuỗi phải chứa số nguyên hợp lệ: `int("42")` $\rightarrow$ `42`.
* **Bẫy lỗi `ValueError`:** `int("3.14")` sẽ báo lỗi đỏ vì chuỗi có dấu chấm thập phân! Muốn chuyển chuỗi `"3.14"` sang số nguyên phải đi qua hai bước: `int(float("3.14"))`.
* Chuyển đổi hệ cơ số từ chuỗi: `int("11111111", 2)` $\rightarrow$ `255`, `int("FF", 16)` $\rightarrow$ `255`.


* **`float(x)`**:
* Chuyển chuỗi `"3.14"`, `"-5"`, `"1e-3"` thành số thực.


* **`str(x)`**:
* Chuyển bất kỳ đối tượng nào thành chuỗi ký tự để nối văn bản hoặc ghi file.


* **`bool(x)`**:
* Chuyển đối tượng sang `True`/`False` theo đúng quy tắc Truthy/Falsy ở mục 2.4.


* **Chuyển đổi ngược sang chuỗi hệ cơ số:** `bin(255)` $\rightarrow$ `'0b11111111'`, `oct(255)` $\rightarrow$ `'0o377'`, `hex(255)` $\rightarrow$ `'0xff'`.

---

## 5. Nhập/Xuất Dữ liệu Chuyên sâu (`Standard I/O`)

### 5.1. Hàm `input()` và kỹ thuật làm sạch đầu vào

* `input(prompt)` luôn dừng chương trình chờ người dùng gõ phím Enter và **luôn trả về kiểu `str**`.
* **Làm sạch dữ liệu ngay khi nhập:** Người dùng thường vô tình gõ thừa dấu cách ở đầu/cuối. Nên kết hợp `.strip()`:
```python
raw_val = input("Nhap nhiet do: ").strip()
temp = float(raw_val)

```


* **Nhập nhiều giá trị trên 1 dòng (hay gặp trong thi lập trình & đọc dữ liệu phân cách):**
```python
# Giả sử nhập: "10 25 40"
a, b, c = map(int, input().split())

```



### 5.2. Hàm `print()` với toàn bộ tham số ẩn

Cú pháp đầy đủ của hàm `print`:
`print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)`

* **`sep` (Separator):** Ký tự chèn giữa các đối tượng được in (mặc định là 1 dấu cách `' '`).
```python
print("2026", "12", "12", sep="-") # Kết quả: 2026-12-12

```


* **`end`:** Ký tự kết thúc sau khi in xong (mặc định là xuống dòng `'\n'`).
```python
print("Dang doc cam bien", end="... ")
print("Hoan tat!") # In trên cùng 1 dòng: Dang doc cam bien... Hoan tat!

```


* **`flush=True`:** Ép hệ điều hành đẩy ngay dữ liệu từ bộ đệm (buffer) ra màn hình Terminal mà không chờ đầy dòng (rất quan trọng khi theo dõi log hệ thống chạy thời gian thực).

### 5.3. Định dạng chuỗi hiện đại với `f-string` (Format Specification Mini-Language)

Cú pháp: `f"{bieu_thuc : [fill][align][width][,][.precision][type]}"`

```python
sensor = "TEMP_01"
temp = 85.4567
voltage = 12500
ratio = 0.875

# 1. Làm tròn số thập phân (.nf)
print(f"Nhiet do: {temp:.2f} C")          # Nhiet do: 85.46 C

# 2. Phân tách hàng nghìn bằng dấu phẩy (,) hoặc gạch dưới (_)
print(f"Dien ap: {voltage:,} mV")        # Dien ap: 12,500 mV

# 3. Định dạng phần trăm (.n%) - Tự động nhân 100 và thêm dấu %
print(f"Hieu suat: {ratio:.1%}")         # Hieu suat: 87.5%

# 4. Căn lề & Độ rộng cột (In bảng dữ liệu trên Terminal)
# < : căn trái, > : căn phải, ^ : căn giữa
print(f"| {sensor:<10} | {temp:>8.2f} |") # | TEMP_01    |    85.46 |

# 5. Đệm số 0 đứng trước (Zero-padding - đặt mã ID thiết bị)
device_num = 7
print(f"DEV_{device_num:04d}")           # DEV_0007

# 6. Hiển thị biểu thức kèm giá trị (Cực hữu ích khi Debug - Python 3.8+)
x = 42
print(f"{x = }, {x * 2 = }")             # x = 42, x * 2 = 84

```

### 5.4. Ký tự thoát (`Escape Sequences`) & Chuỗi thô (`Raw String`)

* `\n`: Xuống dòng mới.
* `\t`: Dấu Tab ngang (4 hoặc 8 khoảng trắng).
* `\\`: In ra một dấu gạch chéo ngược `\`.
* `\"` hoặc `\'`: In ra dấu nháy bên trong chuỗi cùng loại.
* **Chuỗi thô `r"..."` (Raw String):** Vô hiệu hóa toàn bộ ký tự thoát. Bắt buộc dùng khi viết đường dẫn thư mục Windows hoặc biểu thức chính quy (Regex):
```python
path = r"C:\Users\hoang\new_folder\test.py" # Không bị hiểu nhầm \n là xuống dòng và \t là Tab

```



---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part01_variables_datatypes_io.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 01 variables, data types, casting and IO" && git push

```
