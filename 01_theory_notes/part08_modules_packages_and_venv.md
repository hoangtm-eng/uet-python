# PHẦN 8: QUẢN LÝ MODULE, GÓI THƯ VIỆN (`PACKAGES`), CƠ CHẾ `IMPORT` & MÔI TRƯỜNG ẢO `VENV`

## 1. Kiến trúc Module & Cơ chế Nạp Mã nguồn trong Python (`Modules & Import Internals`)

### 1.1. `Module` là gì?

* Bất kỳ một file mã nguồn Python nào có đuôi **`.py`** đều là một **Module** (ví dụ: file `sensor_parser.py` là module tên `sensor_parser`).
* Việc chia chương trình thành nhiều module giúp:
1. **Tách biệt trách nhiệm (Separation of Concerns):** Tách riêng code đọc phần cứng, code xử lý thuật toán và code hiển thị giao diện.
2. **Tái sử dụng (Reusability):** Viết hàm lọc nhiễu 1 lần trong `filters.py` và dùng lại cho 10 dự án khác nhau.
3. **Cô lập không gian tên (Namespace Isolation):** Biến `status` trong `motor.py` không bao giờ đụng độ với biến `status` trong `network.py`.



### 1.2. Chuyện gì xảy ra bên dưới khi chạy lệnh `import my_module`?

Khi Python gặp lệnh `import my_module` lần đầu tiên, nó thực hiện 3 bước:

1. **Tìm kiếm file (Module Search Path — `sys.path`):** Python tìm file `my_module.py` theo đúng thứ tự ưu tiên sau (gặp ở đâu trước thì dừng ngay ở đó):
* Thư mục chứa file đang chạy chính (hoặc thư mục hiện hành).
* Các thư mục khai báo trong biến môi trường hệ điều hành `PYTHONPATH`.
* Thư mục chứa Thư viện Chuẩn của Python (Standard Library: `math`, `json`, `os`...).
* Thư mục chứa các thư viện bên thứ ba cài qua `pip` (`site-packages/`).
*(Bẫy kinh điển: Nếu bạn đặt tên file của mình trùng với tên thư viện chuẩn như `random.py`, `json.py`, `math.py`, Python sẽ nạp nhầm file của bạn thay vì thư viện gốc và gây lỗi `AttributeError`!).*


2. **Biên dịch sang Bytecode (`.pyc`):** Python biên dịch mã nguồn thành mã trung gian bytecode và lưu vào thư mục ẩn `__pycache__/` để những lần chạy sau khởi động nhanh hơn.
3. **Thực thi toàn bộ code cấp cao nhất (Top-level execution) & Lưu cache:** Python chạy từ trên xuống dưới file `my_module.py` để tạo các hàm/biến/class, sau đó lưu đối tượng module vào bộ nhớ đệm `sys.modules`. Nếu các file khác cùng `import my_module`, Python lấy thẳng từ `sys.modules` ra dùng chứ **không chạy lại file đó lần thứ hai**.

---

## 2. Toàn bộ Cú pháp `import` & Quy tắc PEP 8

```python
# 1. Import toàn bộ module (Khuyên dùng nhất - giữ nguyên namespace, không sợ trùng tên hàm)
import math
val = math.sqrt(16)

# 2. Import kèm bí danh (Alias - Chuẩn quốc tế cho các thư viện khoa học/AI)
import numpy as np
import pandas as pd

# 3. Import đích danh từng thành phần cụ thể
from datetime import datetime, timezone
from math import pi, sin, cos

# 4. Import tất cả (Wildcard Import - CẤM DÙNG trong dự án thật!)
# from math import *  -> Gây ô nhiễm không gian tên, làm đè hàm trùng tên và không biết hàm đến từ đâu.

```

### Thứ tự sắp xếp lệnh `import` chuẩn PEP 8 (Đặt ở đầu file)

Luôn chia thành **3 nhóm**, cách nhau bằng 1 dòng trống:

1. **Thư viện Chuẩn của Python** (`import os`, `import sys`, `import json`, `from pathlib import Path`).
2. **Thư viện Bên thứ ba cài qua `pip**` (`import numpy as np`, `import cv2`).
3. **Module nội bộ của chính dự án** (`from core.filters import moving_average`).

---

## 3. Biến Hệ thống `__name__` & Điểm vào Chuẩn `if __name__ == "__main__":`

Đây là cấu trúc **bắt buộc phải có** ở mọi file Python chạy chính trong công nghiệp:

* Khi một file `.py` được chạy trực tiếp bằng lệnh `python3 app.py`, Python tự động gán biến đặc biệt `__name__` bên trong file đó bằng chuỗi `"__main__"`.
* Khi chính file `app.py` đó bị một file khác gọi qua `import app`, Python gán biến `__name__` bên trong `app.py` bằng tên module `"app"`.
* **Ứng dụng:** Đặt toàn bộ mã lệnh chạy thử nghiệm (test) hoặc khởi động chương trình chính bên trong khối `if __name__ == "__main__":` để khi file khác `import` các hàm từ file này sang dùng, các dòng lệnh chạy thử sẽ **không tự động kích hoạt ngoài ý muốn**.

```python
# File: signal_utils.py
def calculate_rms(samples: list[float]) -> float:
    return (sum(x * x for x in samples) / len(samples)) ** 0.5

# Đoạn code dưới đây CHỈ chạy khi gọi trực tiếp: python3 signal_utils.py
# Sẽ KHÔNG chạy khi file khác viết: from signal_utils import calculate_rms
if __name__ == "__main__":
    test_data = [3.0, 4.0]
    print(f"Ket qua kiem thu RMS: {calculate_rms(test_data)}")

```

---

## 4. Kiến trúc Gói Thư viện (`Packages`) & Import Tương đối (`Relative Import`)

### 4.1. Cấu trúc một `Package` chuẩn kỹ sư

Một **Package** là một thư mục chứa nhiều module `.py` liên quan đến nhau, kèm theo một file đặc biệt tên là **`__init__.py`** (có thể để trống hoặc dùng để cấu hình giao diện xuất ra của package):

```text
edge_ai_system/
├── main.py                      # Điểm chạy chính của toàn hệ thống
└── sensors/                     # Package 'sensors'
    ├── __init__.py              # Đánh dấu 'sensors' là một Package chuẩn
    ├── temperature.py           # Module xử lý cảm biến nhiệt
    └── vibration.py             # Module xử lý cảm biến rung động

```

### 4.2. `Absolute Import` vs `Relative Import`

* **Absolute Import (Import tuyệt đối — Khuyên dùng 95% trường hợp):** Chỉ rõ đường dẫn đầy đủ tính từ thư mục gốc của dự án:
```python
# Trong main.py:
from sensors.temperature import read_temp_sensor

```


* **Relative Import (Import tương đối — Chỉ dùng bên trong nội bộ một Package):** Dùng dấu chấm `.` (thư mục hiện tại) hoặc `..` (thư mục cha):
```python
# Trong sensors/vibration.py muốn gọi hàm từ sensors/temperature.py cùng thư mục:
from .temperature import calibrate_offset

```


*(Lưu ý: File có dùng Relative Import không thể chạy trực tiếp bằng `python3 sensors/vibration.py`, mà phải chạy từ thư mục gốc bằng cờ `-m`: `python3 -m sensors.vibration`).*

### 4.3. Kiểm soát xuất khẩu với `__all__`

Bên trong file module hoặc `__init__.py`, nếu khai báo danh sách `__all__ = ["ham_cong_khai_1", "ClassCongKhai"]`, bạn sẽ quy định rõ những thành phần nào được phép xuất ra công khai (các hàm nội bộ bắt đầu bằng dấu gạch dưới `_helper_func()` được hiểu ngầm là hàm riêng tư — Private).

---

## 5. Bảy Module Thư viện Chuẩn Cốt lõi Cho Kỹ sư (`Built-in Standard Library`)

Python đi kèm sẵn bộ thư viện chuẩn khổng lồ ("Batteries Included") không cần cài đặt thêm:

1. **`pathlib` (Thay thế hiện đại cho `os.path` — Xử lý đường dẫn file đa hệ điều hành):**
```python
from pathlib import Path

base_dir = Path(__file__).resolve().parent       # Thư mục chứa file code hiện tại
data_file = base_dir / "data" / "sensors.csv"    # Dùng dấu / nối đường dẫn chuẩn cả Linux lẫn Windows!
print(data_file.exists())                        # Kiểm tra file có tồn tại không
print(data_file.stem, data_file.suffix)          # Tên file ("sensors") và đuôi mở rộng (".csv")

```


2. **`os` & `sys` (Tương tác Hệ điều hành & Tham số dòng lệnh):**
* `os.getenv("API_KEY", "default_key")`: Đọc biến môi trường (tuyệt đối không viết cứng mật khẩu/API key trực tiếp trong code đẩy lên GitHub!).
* `os.makedirs("logs/2026", exist_ok=True)`: Tạo thư mục lồng nhau an toàn (không báo lỗi nếu đã tồn tại).
* `sys.argv`: Danh sách các tham số người dùng truyền vào từ Terminal khi chạy lệnh (`python3 app.py --port 8080`).
* `sys.exit(1)`: Thoát chương trình ngay lập tức với mã lỗi `1` (mã `0` nghĩa là thành công).


3. **`datetime` & `time` (Xử lý Dấu thời gian — Timestamp cho Cảm biến & Log):**
```python
from datetime import datetime, timezone
import time

# Lấy thời gian chuẩn quốc tế UTC định dạng ISO 8601 (Chuẩn lưu trữ database & IoT)
now_utc = datetime.now(timezone.utc).isoformat() # '2026-12-12T15:55:00.123456+00:00'

# Đo thời gian thực thi chính xác tới nano giây (dùng perf_counter, không dùng time.time())
t0 = time.perf_counter()
time.sleep(0.05)                                 # Tạm dừng 50 mili-giây
elapsed_ms = (time.perf_counter() - t0) * 1000

```


4. **`math` & `statistics` (Toán học & Thống kê cơ bản):**
* `math.sqrt()`, `math.sin()`, `math.radians()`, `math.ceil()` (làm tròn lên), `math.floor()` (làm tròn xuống), `math.isnan()`, `math.isinf()`.
* `statistics.mean(data)`, `statistics.median(data)` (trung vị — cực kỳ hiệu quả để lọc nhiễu gai đột biến từ cảm biến!), `statistics.stdev(data)` (độ lệch chuẩn).


5. **`random` (Sinh số ngẫu nhiên & Mô phỏng dữ liệu cảm biến):**
* `random.seed(42)`: Cố định hạt giống ngẫu nhiên để tái lập kết quả kiểm thử giống hệt nhau.
* `random.uniform(20.0, 90.0)`: Sinh số thực ngẫu nhiên trong đoạn `[20.0, 90.0]`.
* `random.choice(items)` / `random.sample(items, k=3)` (lấy mẫu không lặp lại) / `random.shuffle(items)` (xáo trộn tại chỗ).



---

## 6. Môi trường Ảo (`venv`) & Trình quản lý Gói (`pip`) — Quy tắc Sống còn của Dự án

### 6.1. Tại sao BẮT BUỘC phải dùng Môi trường Ảo (`Virtual Environment`)?

* Dự án A của bạn cần thư viện `numpy==1.26`, nhưng Dự án B lại cần `numpy==2.1`. Nếu cài thẳng vào Python toàn cục của máy tính, hai dự án sẽ xung đột và phá hỏng lẫn nhau ("Dependency Hell").
* **Môi trường ảo (`venv`)** tạo ra một bản sao Python độc lập hoàn toàn nằm ngay trong thư mục dự án, cô lập 100% các thư viện cài thêm.

### 6.2. Quy trình 5 Lệnh Chuẩn Kỹ sư với `venv` và `pip` (Chạy trên Terminal Ubuntu/WSL)

```bash
# 1. Tạo môi trường ảo tên là .venv ngay trong thư mục gốc dự án
python3 -m venv .venv

# 2. Kích hoạt môi trường ảo (Trên Linux/Ubuntu/macOS)
source .venv/bin/activate
# (Khi kích hoạt thành công, đầu dòng Terminal sẽ hiện chữ (.venv) màu xanh/trắng)

# 3. Cài đặt thư viện bên thứ ba vào riêng môi trường ảo này
pip install numpy requests

# 4. Đóng băng danh sách toàn bộ thư viện & phiên bản chính xác ra file requirements.txt
pip freeze > requirements.txt

# 5. Khi sang máy tính khác (hoặc clone code từ GitHub về), khôi phục y hệt môi trường bằng 1 lệnh:
pip install -r requirements.txt

# Tắt môi trường ảo khi không dùng nữa:
deactivate

```

> **Lưu ý Git cực kỳ quan trọng:** Luôn thêm dòng `.venv/` vào file `.gitignore`! Tuyệt đối **không bao giờ đẩy thư mục `.venv/` (nặng hàng trăm MB) lên GitHub** — chỉ đẩy file `requirements.txt` nhẹ vài trăm byte là đủ.

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part08_modules_packages_and_venv.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal (và nhớ bổ sung `.venv/` vào `.gitignore`):
```bash
echo ".venv/" >> .gitignore && git add . && git commit -m "docs: add part 08 modules, packages, standard library and venv" && git push

```
