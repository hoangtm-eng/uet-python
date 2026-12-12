# PHẦN 9: ĐỌC/GHI FILE (`TXT, CSV, JSON, BINARY`) & XỬ LÝ NGOẠI LỆ TOÀN DIỆN (`EXCEPTION HANDLING & LOGGING`)

## 1. Giao tiếp Hệ thống Tệp tin (`File I/O`) & Context Manager (`with`)

### 1.1. Cơ chế Mở File & Context Manager (`with open(...) as f:`)

* Khi mở một file bằng hàm `open()`, hệ điều hành cấp phát một **File Descriptor** (con trỏ tài nguyên) và giữ khóa ghi trên ổ đĩa. Nếu quên đóng file (`f.close()`) hoặc chương trình bị sập giữa chừng trước khi kịp chạy tới dòng `f.close()`, dữ liệu trong bộ đệm (buffer) sẽ **bị mất trắng** hoặc gây rò rỉ tài nguyên (Resource Leak).
* **Quy tắc bắt buộc:** Luôn luôn sử dụng khối `with open(...) as f:` (Context Manager). Python đảm bảo gọi phương thức ngầm `__exit__()` để tự động xả bộ đệm và đóng file an toàn trong mọi tình huống — kể cả khi bên trong khối `with` xảy ra lỗi nghiêm trọng.

### 1.2. Toàn bộ các Chế độ Mở File (`File Modes`) & Mã hóa (`Encoding`)

Cú pháp chuẩn: `open(file_path, mode="r", encoding="utf-8", newline="")`

| Chế độ (`mode`) | Tên gọi | Hành vi khi file **ĐÃ tồn tại** | Hành vi khi file **CHƯA tồn tại** | Vị trí con trỏ ban đầu |
| --- | --- | --- | --- | --- |
| `"r"` | Read (Mặc định) | Mở để đọc | Báo lỗi `FileNotFoundError` | Đầu file (`0`) |
| `"w"` | Write | **XÓA SẠCH toàn bộ nội dung cũ** | Tự động tạo file mới | Đầu file (`0`) |
| `"a"` | Append | Giữ nguyên nội dung cũ, ghi nối tiếp | Tự động tạo file mới | **Cuối file** |
| `"x"` | Exclusive Creation | **Báo lỗi `FileExistsError**` (Chống ghi đè) | Tự động tạo file mới | Đầu file (`0`) |
| `"r+"` | Read & Write | Đọc và ghi đè tại vị trí con trỏ | Báo lỗi `FileNotFoundError` | Đầu file (`0`) |
| `"rb"` / `"wb"` | Binary Mode | Đọc/Ghi dạng `bytes` thô (ảnh, model AI, file `.bin`) — **không truyền `encoding**` | Tương tự `"r"` / `"w"` | Đầu file (`0`) |

> **Bẫy hệ điều hành Windows vs Linux:** Trên Windows, Python mặc định dùng bảng mã hệ thống (như `cp1252`) thay vì `UTF-8`, gây lỗi `UnicodeDecodeError` khi đọc tiếng Việt hoặc ký hiệu kỹ thuật (`°C`, `µs`). **Luôn tường minh tham số `encoding="utf-8"**` ở mọi lệnh `open()` văn bản.

### 1.3. Đọc File An toàn & Tối ưu RAM (`Small Files` vs `Gigabyte Log Files`)

```python
from pathlib import Path

log_path = Path("data/sensor_stream.log")

# CÁCH 1: Đọc từng dòng bằng Iterator (BẮT BUỘC dùng cho file lớn hàng GB - chỉ tốn vài KB RAM!)
with open(log_path, mode="r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        clean_line = line.strip()
        if "ERROR" in clean_line:
            print(f"Dong {line_num}: {clean_line}")

# CÁCH 2: Đọc toàn bộ file nhỏ vào 1 chuỗi hoặc list các dòng (Chỉ dùng cho file cấu hình nhỏ < 10MB)
with open(log_path, mode="r", encoding="utf-8") as f:
    full_text = f.read()           # Trả về 1 str duy nhất
    # f.seek(0)                    # Đưa con trỏ đọc quay lại đầu file (byte 0) nếu muốn đọc lại
    # lines = f.readlines()        # Trả về list[str], mỗi phần tử giữ nguyên '\n' ở cuối

```

### 1.4. Ghi File Chuẩn Kỹ thuật (`write` vs `writelines`)

* `f.write(text)`: Ghi một chuỗi `str` vào file (không tự động thêm dấu xuống dòng `\n`, bạn phải tự thêm `\n`) và trả về số ký tự đã ghi.
* `f.writelines(iterable_of_strings)`: Ghi một danh sách các chuỗi vào file (cũng **không** tự thêm `\n` giữa các phần tử).
* `f.flush()`: Ép hệ điều hành ghi ngay dữ liệu từ bộ đệm RAM xuống ổ cứng vật lý ngay lập tức (quan trọng khi ghi log sự cố trước khi thiết bị mất điện).

---

## 2. Xử lý Định dạng Dữ liệu Công nghiệp: `CSV` & `JSON`

### 2.1. Module `csv` (Dữ liệu Bảng & Chuỗi thời gian Cảm biến)

* **Tại sao KHÔNG dùng `.split(",")` để đọc file CSV?** Vì dữ liệu thực tế thường chứa dấu phẩy nằm bên trong dấu ngoặc kép (ví dụ: `"Motor A, Zone 1",85.5,OK`), dùng `.split(",")` sẽ cắt sai cột. Module `csv` xử lý chuẩn xác theo chuẩn RFC 4180.
* **Lưu ý tham số `newline=""`:** Khi mở file CSV bằng `open()`, bắt buộc truyền `newline=""` để module `csv` tự kiểm soát ký tự xuống dòng, tránh bị chèn dòng trắng xen kẽ trên Windows.

```python
import csv

# 1. GHI FILE CSV BẰNG DictWriter (Chuẩn nhất - không bao giờ nhầm thứ tự cột)
sensor_records = [
    {"timestamp": "2026-12-12T10:00:00Z", "sensor_id": "S1", "temp": 45.2, "status": "OK"},
    {"timestamp": "2026-12-12T10:01:00Z", "sensor_id": "S2", "temp": 89.5, "status": "OVERHEAT"},
]
fieldnames = ["timestamp", "sensor_id", "temp", "status"]

with open("report.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()            # Ghi dòng tiêu đề cột đầu tiên
    writer.writerows(sensor_records) # Ghi toàn bộ danh sách dict

# 2. ĐỌC FILE CSV BẰNG DictReader (Tự động biến mỗi dòng thành 1 Dictionary!)
with open("report.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Lưu ý: Mọi giá trị đọc từ CSV đều là kiểu str, phải ép kiểu số học!
        temp_val = float(row["temp"])
        if temp_val > 80.0:
            print(f"Canh bao tu CSV: {row['sensor_id']} = {temp_val}C")

```

### 2.2. Module `json` (Chuẩn Giao tiếp API, Cấu hình Hệ thống & IoT MQTT)

JSON (JavaScript Object Notation) là ngôn ngữ chung để trao đổi dữ liệu giữa Python, C++, Web Backend và Cloud.

* **Bảng ánh xạ kiểu dữ liệu giữa Python và JSON:**
* Python `dict` $\leftrightarrow$ JSON `object` `{...}`
* Python `list` / `tuple` $\leftrightarrow$ JSON `array` `[...]`
* Python `str` $\leftrightarrow$ JSON `string` `"..."` (JSON bắt buộc dùng nháy kép `""`, không chấp nhận nháy đơn `''`)
* Python `int` / `float` $\leftrightarrow$ JSON `number`
* Python `True` / `False` $\leftrightarrow$ JSON `true` / `false` (viết thường)
* Python `None` $\leftrightarrow$ JSON `null`
* *(Lưu ý: JSON chỉ hỗ trợ `key` là chuỗi `str`; nếu dùng `int` làm key trong Python khi xuất sang JSON nó tự động bị ép thành `str`).*


* **Phân biệt 4 hàm cốt lõi (Nhớ mẹo: có chữ `s` ở cuối là làm việc với `str` trong RAM, không có `s` là làm việc trực tiếp với đối tượng `File`):**
1. `json.dump(obj, file, indent=4, ensure_ascii=False)`: Ghi đối tượng Python ra **file JSON** (`indent=4` để format thụt lề dễ đọc; `ensure_ascii=False` để giữ nguyên tiếng Việt có dấu thay vì mã hóa thành `\uXXXX`).
2. `json.load(file)`: Đọc từ **file JSON** và chuyển thành đối tượng Python (`dict`/`list`).
3. `json.dumps(obj)`: Chuyển đối tượng Python thành **chuỗi JSON (`str`)** để gửi qua mạng/MQTT.
4. `json.loads(json_str)`: Giải mã **chuỗi JSON (`str`)** nhận từ mạng thành đối tượng Python.



```python
import json

config = {
    "device_id": "EDGE_GATEWAY_01",
    "sampling_rate_hz": 100,
    "active_sensors": ["S1", "S2", "S3"],
    "alert_webhook": None
}

# Ghi ra file config.json
with open("config.json", mode="w", encoding="utf-8") as f:
    json.dump(config, f, indent=4, ensure_ascii=False)

# Đọc lại từ file config.json
with open("config.json", mode="r", encoding="utf-8") as f:
    loaded_config = json.load(f)

```

---

## 3. Hệ thống Xử lý Ngoại lệ Toàn diện (`Exception Handling`)

### 3.1. Phân cấp Ngoại lệ (`Exception Hierarchy`) & Các Lỗi Kinh điển

Trong Python, mọi lỗi khi chạy (Runtime Error) đều là một đối tượng kế thừa từ lớp gốc `BaseException`:

* `BaseException`
* `SystemExit` (Gọi `sys.exit()`)
* `KeyboardInterrupt` (Người dùng bấm `Ctrl + C`)
* `Exception` (**Lớp cha của mọi lỗi lập trình thông thường mà ta cần bắt**)
* `ValueError`: Đúng kiểu dữ liệu nhưng sai giá trị (ví dụ: `float("abc")`, `int("3.14")`).
* `TypeError`: Sai kiểu dữ liệu (ví dụ: `"temp: " + 85`, `len(123)`).
* `KeyError`: Truy cập `key` không tồn tại trong `dict`.
* `IndexError`: Truy cập chỉ số vượt ngoài phạm vi `list`/`tuple`/`str`.
* `ZeroDivisionError`: Chia cho `0` hoặc `0.0`.
* `FileNotFoundError` / `PermissionError` / `IsADirectoryError` (thuộc nhóm `OSError`).
* `json.JSONDecodeError`: Dữ liệu JSON bị hỏng cú pháp.





### 3.2. Cấu trúc 4 Mệnh đề Hoàn chỉnh: `try / except / else / finally`

```python
def parse_sensor_file(filepath: str) -> list[float]:
    readings = []
    try:
        # 1. Khối code có nguy cơ phát sinh lỗi
        with open(filepath, mode="r", encoding="utf-8") as f:
            for line in f:
                readings.append(float(line.strip()))
    
    except FileNotFoundError:
        # 2a. Chạy khi file không tồn tại
        print(f"[ERROR] Khong tim thay file du lieu: {filepath}")
    
    except ValueError as err:
        # 2b. Chạy khi dữ liệu bên trong file không ép kiểu float được
        # Biến 'err' chứa thông báo lỗi chi tiết từ Python
        print(f"[ERROR] Du lieu cam bien bi hong dinh dang: {err}")
    
    except (PermissionError, OSError) as err:
        # 2c. Gom nhiều loại lỗi có chung cách xử lý vào một tuple
        print(f"[ERROR] Loi he dieu hanh khi truy cap file: {err}")
    
    else:
        # 3. CHỈ CHẠY KHI KHỐI 'try' HOÀN THÀNH 100% MÀ KHÔNG CÓ BẤT KỲ LỖI NÀO!
        # (Tách biệt code xử lý thành công khỏi vùng bắt lỗi để tránh bắt nhầm lỗi logic)
        print(f"[SUCCESS] Da nap thanh cong {len(readings)} mau du lieu.")
    
    finally:
        # 4. LUÔN LUÔN CHẠY Ở MỌI TRƯỜNG HỢP (dù có lỗi, không lỗi, hay gặp return!)
        # Dùng để giải phóng kết nối mạng, đóng cổng Serial UART, tắt chân GPIO phần cứng.
        print("[CLEANUP] Ket thuc phien doc du lieu.")
    
    return readings

```

### 3.3. Bốn Quy tắc Vàng Chống "Nuốt Lỗi" (Anti-Patterns)

1. **TUYỆT ĐỐI CẤM dùng `except:` trống trơn (Bare Except):** Vì `except:` bắt cả `KeyboardInterrupt` (làm bạn không thể bấm `Ctrl + C` để tắt chương trình treo!) và che giấu cả lỗi chính tả `NameError` của chính bạn. Tối thiểu phải viết `except Exception as e:`.
2. **Không bao bọc cả một hàm 100 dòng trong một khối `try` duy nhất:** Chỉ bọc đúng 1–3 dòng code thực sự có khả năng lỗi (như mở file, gọi mạng, ép kiểu đầu vào).
3. **Không dùng `try/except` để thay thế cho kiểm tra điều kiện thông thường:** Nếu có thể kiểm tra trước bằng `if key in my_dict:` hoặc `if divisor != 0:`, hãy dùng `if` (nhanh hơn nhiều so với cơ chế bắt ngoại lệ).
4. **Chủ động ném lỗi bằng `raise` & Tạo Ngoại lệ Tùy chỉnh (`Custom Exceptions`):**
Khi viết thư viện hoặc module xử lý phần cứng, hãy định nghĩa các lớp lỗi riêng để báo cáo chính xác bản chất sự cố:

```python
class SensorOutOfRangeError(Exception):
    """Ngoại lệ phát sinh khi giá trị cảm biến vượt ngưỡng vật lý cho phép."""
    def __init__(self, sensor_id: str, value: float, limit: float):
        self.sensor_id = sensor_id
        self.value = value
        self.limit = limit
        super().__init__(f"Cam bien {sensor_id} do duoc {value} (vuot nguong {limit})")

def validate_temperature(sensor_id: str, temp: float) -> None:
    if not (-50.0 <= temp <= 150.0):
        raise SensorOutOfRangeError(sensor_id, temp, 150.0)

```

---

## 4. Hệ thống Ghi Nhật ký Chuẩn Công nghiệp (`logging` thay thế `print`)

Trong hệ thống Edge AI / Backend chạy 24/7, kỹ sư **không dùng `print()**` để theo dõi lỗi vì `print()` không có dấu thời gian, không phân cấp mức độ nghiêm trọng và không tự lưu ra file xoay vòng. Hãy dùng module chuẩn `logging` với **5 cấp độ nghiêm trọng** từ thấp đến cao:
`DEBUG (10)` < `INFO (20)` < `WARNING (30)` < `ERROR (40)` < `CRITICAL (50)`.

```python
import logging

# Cấu hình định dạng log chuẩn: Thời gian | Cấp độ | Tên module | Nội dung
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("system.log", encoding="utf-8"), # Ghi ra file
        logging.StreamHandler()                                # In đồng thời ra Terminal
    ]
)

logger = logging.getLogger("EdgeSensorMonitor")

logger.debug("Chi tiet goi tin hex: 0x4A 0x1F")   # Bị ẩn vì level đang đặt là INFO
logger.info("Khoi dong dich vu doc cam bien thanh cong.")
logger.warning("Nhiet do dong co S1 cham nguong 78.5C.")
logger.error("Mat ket noi voi cam bien S3 qua cong /dev/ttyUSB0.")
try:
    1 / 0
except ZeroDivisionError:
    # logger.exception tự động ghi kèm toàn bộ Traceback (vết ngăn xếp lỗi) ra file log!
    logger.exception("Loi nghiem trong trong vong lap tinh toan!")

```

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part09_file_io_and_exception_handling.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 09 file IO (txt, csv, json), exception handling and logging" && git push

```
