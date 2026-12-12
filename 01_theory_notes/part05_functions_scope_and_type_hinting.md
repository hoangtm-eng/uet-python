# PHẦN 5: HÀM TOÀN DIỆN, PHẠM VI BIẾN (`LEGB`), CLOSURE, LAMBDA & TYPE HINTING

## 1. Bản chất Kỹ thuật của Hàm (`Functions as First-Class Objects`)

### 1.1. Hàm là một Đối tượng Hạng nhất (First-Class Object)

* Trong Python, hàm không chỉ là một khối lệnh tĩnh mà là một **đối tượng thực sự trong RAM** (tương tự như `int`, `str`, `list`).
* Do đó, một hàm có thể:
1. Gán vào một biến khác (`fn = calculate_avg`).
2. Lưu trữ bên trong `list` hoặc `dict` (dùng để xây dựng bảng điều phối lệnh — Command Dispatch Table thay cho chuỗi `if-elif` dài dòng).
3. Truyền làm đối số vào một hàm khác (Higher-Order Function).
4. Được trả về làm kết quả từ một hàm khác (Closure / Decorator).



### 1.2. Cơ chế Truyền Tham số: `Call by Object Reference` (Pass by Assignment)

* Python **không** truyền theo tham trị thuần túy (Pass by Value) cũng **không** truyền theo tham chiếu thuần túy (Pass by Reference) như C++. Python truyền **bản sao của nhãn tham chiếu (Object Reference)** trỏ tới đối tượng gốc trong RAM:
* **Nếu truyền đối tượng Bất biến (`Immutable`: `int`, `float`, `str`, `tuple`):** Mọi phép gán lại bên trong hàm chỉ làm nhãn cục bộ trỏ sang vùng nhớ mới; biến gốc bên ngoài **hoàn toàn không bị thay đổi**.
* **Nếu truyền đối tượng Khả biến (`Mutable`: `list`, `dict`, `set`):** Nếu bên trong hàm gọi phương thức sửa đổi tại chỗ (như `.append()`, `data["key"] = val`), **dữ liệu gốc bên ngoài hàm sẽ bị biến đổi theo!** (Muốn bảo vệ dữ liệu gốc, phải truyền bản sao `func(data.copy())`).



```python
def modify_data(val, readings):
    val += 10                  # Tạo int mới, không ảnh hưởng biến gốc bên ngoài
    readings.append(99.9)      # Sửa trực tiếp list gốc trong RAM!

x = 5
sensor_list = [10.0, 20.0]
modify_data(x, sensor_list)

print(x)            # 5 (không đổi)
print(sensor_list)  # [10.0, 20.0, 99.9] (đã bị thay đổi!)

```

### 1.3. Cơ chế `return` & Trả về Đa giá trị (`Tuple Packing/Unpacking`)

* Một hàm có thể trả về nhiều giá trị cùng lúc bằng cách ngăn cách bởi dấu phẩy — thực chất Python tự động đóng gói chúng thành một `tuple`.
* Nếu hàm kết thúc mà không gặp lệnh `return` (hoặc viết `return` đứng một mình), Python ngầm định trả về `None`.

```python
def analyze_signal(samples: list[float]) -> tuple[float, float]:
    return min(samples), max(samples)   # Tự động đóng gói thành tuple (min_val, max_val)

low, high = analyze_signal([12.5, 45.0, 88.2])  # Giải nén (Unpacking) trực tiếp ra 2 biến

```

---

## 2. Hệ thống 5 Loại Tham số Toàn diện (`Function Parameters & Arguments`)

Thứ tự khai báo tham số trong định nghĩa hàm **BẮT BUỘC** tuân theo trình tự nghiêm ngặt từ trái sang phải:
`def func(pos_only, /, standard, *, kw_only, **kwargs):` *(chi tiết chuẩn đầy đủ bên dưới)*.

### 2.1. Tham số Vị trí (`Positional`) & Tham số Từ khóa (`Keyword`)

* **Positional Arguments:** Truyền đúng theo thứ tự khai báo từ trái sang phải.
* **Keyword Arguments:** Chỉ định rõ `tên_tham_số = giá_trị` khi gọi hàm (giúp code tự giải thích và không sợ nhầm thứ tự).
* **Quy tắc vàng:** Khi gọi hàm, mọi `Positional Argument` phải đứng **trước** `Keyword Argument`.

### 2.2. Tham số Mặc định (`Default Arguments`) & Bẫy Mutable Default Argument

* Cho phép đặt giá trị dự phòng nếu người gọi không truyền đối số đó.
* **BẪY CHẾT NGƯỜI KINH ĐIỂN CỦA PYTHON (`Mutable Default Argument Trap`):**
* Giá trị mặc định của tham số chỉ được Python khởi tạo **ĐÚNG 1 LẦN DUY NHẤT** tại thời điểm hàm được định nghĩa (`def`), **không** khởi tạo lại mỗi lần hàm được gọi!
* Nếu đặt giá trị mặc định là `list` hoặc `dict` rỗng (`def log_data(item, history=[]):`), mọi lần gọi hàm không truyền `history` sẽ **cộng dồn mãi mãi vào cùng một danh sách duy nhất đó**.
* **Cách khắc phục chuẩn 100%:** Luôn dùng `None` làm giá trị mặc định cho các kiểu `Mutable` và khởi tạo bên trong thân hàm.



```python
# SAI (Bẫy bộ nhớ dùng chung giữa các lần gọi):
# def add_reading(val, buffer=[]):
#     buffer.append(val)
#     return buffer

# ĐÚNG (Chuẩn kỹ sư):
def add_reading(val: float, buffer: list[float] | None = None) -> list[float]:
    if buffer is None:
        buffer = []
    buffer.append(val)
    return buffer

```

### 2.3. Tham số Bất định: `*args` và `**kwargs`

* **`*args` (Arbitrary Positional Arguments):** Gom tất cả các đối số vị trí dư thừa truyền vào thành một **`tuple`** tên là `args`.
* **`**kwargs` (Arbitrary Keyword Arguments):** Gom tất cả các đối số dạng `key=value` dư thừa truyền vào thành một **`dictionary`** tên là `kwargs`.
* **Thứ tự chuẩn trong hàm:** `(tham_so_thuong, *args, tham_so_mac_dinh, **kwargs)`.

```python
def configure_device(device_id: str, *channels: int, **settings) -> None:
    print(f"Thiet bi: {device_id}")
    print(f"Cac kenh kich hoat (tuple): {channels}")
    print(f"Cau hinh bo sung (dict): {settings}")

configure_device("ESP32_01", 1, 2, 4, baud_rate=115200, timeout=5.0)
# channels -> (1, 2, 4)
# settings -> {'baud_rate': 115200, 'timeout': 5.0}

```

### 2.4. Toán tử Giải nén khi Gọi hàm (`Argument Unpacking: *` và `**`)

Ngược lại với lúc định nghĩa hàm, khi gọi hàm ta có thể dùng `*` để bung một `list`/`tuple` thành các đối số vị trí, và `**` để bung một `dict` thành các đối số từ khóa:

```python
def connect(host: str, port: int, ssl: bool) -> None:
    print(f"Connecting to {host}:{port} (SSL={ssl})")

config = {"host": "192.168.1.10", "port": 1883, "ssl": True}
connect(**config)  # Tương đương: connect(host="192.168.1.10", port=1883, ssl=True)

```

### 2.5. Ép kiểu truyền Tham số: `/` (Positional-Only) và `*` (Keyword-Only) — Python 3.8+

Dùng khi thiết kế API/Thư viện chuyên nghiệp để ngăn người dùng gọi sai cách:

* Mọi tham số đứng **trước dấu `/**` bắt buộc phải truyền theo **vị trí** (không được ghi tên tham số).
* Mọi tham số đứng **sau dấu `***` bắt buộc phải truyền theo **tên từ khóa** (giúp tránh nhầm lẫn các cờ `True/False` hoặc ngưỡng số học).

```python
def set_threshold(sensor_id, /, *, min_val, max_val):
    print(f"{sensor_id}: [{min_val}, {max_val}]")

set_threshold("S1", min_val=10.0, max_val=85.0)  # Hợp lệ
# set_threshold(sensor_id="S1", min_val=10.0, max_val=85.0) -> Lỗi TypeError (vì sensor_id trước /)
# set_threshold("S1", 10.0, 85.0) -> Lỗi TypeError (vì min_val, max_val sau *)

```

---

## 3. Quy tắc Phạm vi Biến `LEGB` & Không gian tên (`Namespaces`)

Khi bạn gọi một tên biến bên trong hàm, Python tìm kiếm giá trị của biến đó theo đúng **4 vòng tròn đồng tâm từ trong ra ngoài (LEGB Rule)**:

1. **`L` — Local (Cục bộ):** Bên trong hàm hiện tại (bao gồm cả tham số của hàm).
2. **`E` — Enclosing (Bao đóng):** Bên trong các hàm cha bao bọc bên ngoài hàm hiện tại (trong trường hợp hàm lồng trong hàm).
3. **`G` — Global (Toàn cục):** Ở cấp cao nhất của file `.py` (module) hiện tại.
4. **`B` — Built-in (Tích hợp sẵn):** Các tên có sẵn của Python (`len`, `max`, `print`, `ValueError`...).
*(Nếu tìm qua cả 4 tầng không thấy $\rightarrow$ Báo lỗi `NameError`).*

### Từ khóa `global` và `nonlocal`

* Mặc định, bên trong hàm bạn **đọc** được biến `Global` nhưng **không thể gán đè** lên nó (nếu viết `x = 10` bên trong hàm, Python tự tạo ra một biến `Local` tên `x` mới toanh che khuất biến `Global`).
* **`global x`:** Khai báo rằng lệnh gán bên trong hàm sẽ sửa trực tiếp biến `x` ở tầng `Global`. *(Lưu ý kỹ thuật: Hạn chế tối đa dùng `global` trong dự án lớn vì làm code khó kiểm soát trạng thái; hãy truyền tham số và dùng `return` thay thế).*
* **`nonlocal x`:** Dùng trong hàm lồng nhau để sửa trực tiếp biến `x` ở hàm cha (`Enclosing`).

```python
counter = 0  # Global

def increment():
    global counter
    counter += 1

```

---

## 4. Hàm Ẩn danh (`Lambda`), Closure & Higher-Order Functions

### 4.1. Hàm `Lambda` (Anonymous Single-Expression Function)

* Cú pháp: `lambda tham_so_1, tham_so_2 : bieu_thuc_tra_ve`
* **Giới hạn kỹ thuật:** Chỉ chứa **1 biểu thức duy nhất** (không chứa `if/else` dạng khối, không chứa `for`, `while`, không cần từ khóa `return` vì kết quả biểu thức tự động được trả về).
* **Ứng dụng thực chiến số 1:** Làm khóa sắp xếp (`key=`) cho hàm `sorted()` hoặc `.sort()`:
```python
sensors = [
    {"id": "S1", "temp": 72.5},
    {"id": "S2", "temp": 91.0},
    {"id": "S3", "temp": 45.2}
]
# Sắp xếp danh sách cảm biến theo nhiệt độ giảm dần
sorted_sensors = sorted(sensors, key=lambda s: s["temp"], reverse=True)

```



### 4.2. Bộ ba Hàm bậc cao kinh điển (`map`, `filter`, `sorted`)

* `map(func, iterable)`: Áp dụng hàm `func` lên từng phần tử (trả về Iterator).
* `filter(func, iterable)`: Giữ lại các phần tử mà `func(x)` trả về `True` (trả về Iterator).
*(Trong Python hiện đại, List Comprehension thường được ưu tiên hơn `map`/`filter` vì dễ đọc hơn, trừ khi kết hợp với các hàm có sẵn như `map(float, raw_strings)`).*

### 4.3. `Closure` (Hàm bao đóng — Ghi nhớ trạng thái mà không cần biến toàn cục)

Là một hàm con được định nghĩa bên trong hàm cha, được hàm cha trả về, và **vẫn ghi nhớ được giá trị các biến của hàm cha** ngay cả khi hàm cha đã chạy xong:

```python
def make_threshold_checker(limit: float):
    # Biến 'limit' nằm ở tầng Enclosing
    def is_overheat(current_temp: float) -> bool:
        return current_temp > limit  # Hàm con ghi nhớ giá trị 'limit'
    return is_overheat

check_motor_a = make_threshold_checker(80.0)
check_motor_b = make_threshold_checker(105.0)

print(check_motor_a(85.0))  # True
print(check_motor_b(85.0))  # False

```

### 4.4. Khái niệm nền tảng về `Decorator` (`@decorator`)

Decorator thực chất là một **Closure nhận vào một hàm và trả về một hàm mới đã được bọc thêm tính năng** (như đo thời gian chạy, ghi log, kiểm tra quyền truy cập) mà không làm thay đổi mã nguồn hàm gốc:

```python
import time

def measure_time(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[BENCHMARK] Ham '{func.__name__}' chay mat {(end - start)*1000:.3f} ms")
        return result
    return wrapper

@measure_time
def process_batch(n: int) -> int:
    return sum(i * i for i in range(n))

process_batch(100_000)

```

---

## 5. Type Hinting & Docstring Chuẩn Kỹ sư Phần mềm

### 5.1. Type Hinting (Chú thích Kiểu dữ liệu — PEP 484)

* Python là ngôn ngữ định kiểu động (Dynamic Typing), nhưng trong các dự án phần mềm lớn và hệ thống AI, **bắt buộc phải viết Type Hinting** để:
1. VS Code tự động gợi ý chính xác các phương thức của biến (IntelliSense).
2. Công cụ kiểm tra tĩnh (như `mypy`, `pyright`) phát hiện lỗi sai kiểu dữ liệu **trước khi chạy chương trình**.
3. Người đọc (và chính bạn 6 tháng sau) hiểu ngay đầu vào/đầu ra của hàm.



```python
# Cú pháp chuẩn Python 3.10+ (không cần import List, Dict, Optional từ typing nữa)
def filter_anomalies(
    readings: list[float],
    threshold: float = 80.0,
    metadata: dict[str, str] | None = None
) -> list[float]:
    """Lọc ra các giá trị cảm biến vượt ngưỡng an toàn.

    Args:
        readings: Danh sách các mẫu đo nhiệt độ (độ C).
        threshold: Ngưỡng cảnh báo quá nhiệt, mặc định 80.0.
        metadata: Thông tin bổ sung của trạm đo (tùy chọn).

    Returns:
        Danh sách mới chỉ chứa các giá trị vượt quá threshold.
    """
    return [val for val in readings if val > threshold]

```

### 5.2. Nguyên tắc Thiết kế Hàm Sạch (Clean Function Principles)

1. **Nguyên lý Đơn trách nhiệm (Single Responsibility Principle):** Một hàm chỉ làm **một việc duy nhất** (ví dụ: tách riêng hàm `read_sensor_data()`, hàm `clean_noise()`, và hàm `save_report()` — không nhồi cả 3 vào một hàm dài 100 dòng).
2. **Hàm thuần khiết (Pure Function) khi có thể:** Với cùng một đầu vào, hàm luôn trả về cùng một đầu ra và không gây tác dụng phụ (Side Effects) lên biến toàn cục hay file bên ngoài — giúp việc kiểm thử (Unit Testing) dễ dàng gấp 10 lần.
3. **Đặt tên hàm bắt đầu bằng Động từ:** `calculate_rms()`, `parse_packet()`, `validate_packet()`, `is_valid()` (hàm trả về `bool` nên bắt đầu bằng `is_`, `has_`, `can_`).

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part05_functions_scope_and_type_hinting.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 05 functions, LEGB scope, closure, lambda and type hinting" && git push

```
