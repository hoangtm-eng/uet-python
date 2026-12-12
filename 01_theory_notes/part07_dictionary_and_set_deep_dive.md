# PHẦN 7: CẤU TRÚC DỮ LIỆU `DICTIONARY` & `SET` CHUYÊN SÂU (`HASH TABLES, SET ALGEBRA & COLLECTIONS`)

## 1. Bản chất Bảng băm (`Hash Table`) & Quy tắc `Hashable`

### 1.1. Tại sao `Dictionary` và `Set` tra cứu siêu tốc $O(1)$?

* Khác với `List` phải dò tuần tự từng phần tử từ đầu đến cuối ($O(n)$), cả `dict` và `set` trong Python đều được cài đặt bên dưới CPython bằng cấu trúc **Bảng băm địa chỉ mở (Open-Addressing Hash Table)**.
* Khi đưa một khóa `key` vào, Python chạy hàm băm tích hợp `hash(key)` để biến khóa đó thành một số nguyên 64-bit, sau đó dùng phép toán bit để tính thẳng ra **địa chỉ ô nhớ (slot)** trong bảng. Nhờ vậy, tìm kiếm một cảm biến trong danh sách **10 phần tử** hay **10 triệu phần tử** đều tốn thời gian gần như bằng nhau ($O(1)$).
* **Đánh đổi bộ nhớ (Space-Time Tradeoff):** Để duy trì tốc độ $O(1)$ và tránh va chạm băm (Hash Collision), Python luôn giữ cho bảng băm có khoảng 1/3 số ô trống — nghĩa là `dict` và `set` tốn nhiều RAM hơn `list` hay `tuple`.

### 1.2. Điều kiện bắt buộc để làm `Key` của `Dict` hoặc phần tử của `Set` (`Hashability`)

* Một đối tượng chỉ có thể làm `key` của `dict` hoặc phần tử của `set` khi và chỉ khi nó là **Hashable** (có giá trị băm `hash()` không bao giờ thay đổi trong suốt vòng đời và so sánh bằng được qua `==`).
* **Các kiểu Hashable (Hợp lệ):** `int`, `float`, `bool`, `str`, `bytes`, `None`, `frozenset`, và `tuple` *(với điều kiện mọi phần tử bên trong `tuple` cũng phải là Hashable)*.
* **Các kiểu Unhashable (Báo lỗi `TypeError: unhashable type`):** `list`, `dict`, `set` (vì nội dung bên trong chúng có thể bị thay đổi làm thay đổi giá trị băm).
* **Bẫy kỹ thuật với `True`, `1`, `1.0` trong `dict` và `set`:**
* Vì trong Python `True == 1 == 1.0` và `hash(True) == hash(1) == hash(1.0) == 1`, nếu bạn tạo `{1: "A", True: "B"}`, Python coi chúng là **cùng một khóa**: giá trị sẽ bị ghi đè thành `"B"` nhưng khóa đầu tiên `1` vẫn được giữ nguyên (`{1: 'B'}`).



---

## 2. Cấu trúc Dữ liệu `Dictionary` Toàn diện (`dict`)

### 2.1. Đặc tính Bảo toàn Thứ tự (`Insertion Order Preservation`)

* Kể từ Python 3.7+, `Dictionary` **chính thức bảo toàn thứ tự chèn (Insertion-ordered)** — khi duyệt qua `dict`, các cặp `key: value` luôn xuất hiện theo đúng trình tự bạn đã thêm chúng vào. (Nếu cập nhật giá trị của một `key` đã có, vị trí của `key` đó giữ nguyên; chỉ khi xóa `del` rồi thêm lại nó mới nhảy xuống cuối).

### 2.2. Bốn cách khởi tạo `Dictionary`

```python
# 1. Ngoặc nhọn chuẩn (Nhanh nhất)
s1 = {"id": "TEMP_01", "temp": 45.0, "status": "OK"}

# 2. Hàm khởi tạo dict() với tham số từ khóa (Key tự động thành chuỗi)
s2 = dict(id="TEMP_02", temp=88.5, status="OVERHEAT")

# 3. Từ danh sách các cặp (key, value) hoặc hàm zip()
keys = ["id", "temp", "status"]
vals = ["TEMP_03", 32.0, "ERROR"]
s3 = dict(zip(keys, vals))

# 4. Tạo nhanh từ danh sách các key với cùng một giá trị khởi tạo mặc định
sensor_ids = ["S1", "S2", "S3"]
initial_temps = dict.fromkeys(sensor_ids, 0.0)
# -> {'S1': 0.0, 'S2': 0.0, 'S3': 0.0}
# BẪY LỚN: Không truyền list/dict rỗng vào fromkeys (vd: dict.fromkeys(ids, []))
# vì tất cả các key sẽ trỏ chung vào ĐÚNG 1 list duy nhất trong RAM!

```

### 2.3. Toàn bộ Phương thức Truy xuất, Cập nhật & Gộp `Dictionary`

```python
sensor = {"id": "S1", "temp": 45.0, "status": "OK"}

# --- 1. TRUY XUẤT AN TOÀN ---
t1 = sensor["temp"]                     # 45.0 (Lỗi KeyError nếu key không tồn tại)
t2 = sensor.get("voltage", 3.3)         # Trả về 3.3 nếu không có "voltage" (mặc định là None)

# setdefault(key, default): Nếu key đã có -> trả về giá trị hiện tại.
# Nếu key chưa có -> TỰ ĐỘNG THÊM key: default vào dict rồi trả về default!
zone = sensor.setdefault("zone", "LINE_1")

# --- 2. XÓA PHẦN TỬ ---
removed_val = sensor.pop("zone")        # Xóa key "zone" và trả về giá trị (lỗi KeyError nếu không có)
safe_val = sensor.pop("missing", None)  # Không lỗi nếu thiếu key, trả về None
last_item = sensor.popitem()            # Xóa và trả về cặp (key, value) CUỐI CÙNG theo thứ tự LIFO
del sensor["status"]                    # Xóa trực tiếp cặp key-value

# --- 3. CẬP NHẬT & GỘP DICTIONARY (PYTHON 3.9+) ---
base_cfg = {"baud": 9600, "timeout": 1.0, "port": "/dev/ttyUSB0"}
override_cfg = {"baud": 115200, "parity": "N"}

# Cách A: Toán tử gộp | (Merge - Tạo dict mới, giữ nguyên 2 dict gốc; giá trị bên phải đè bên trái)
final_cfg = base_cfg | override_cfg
# -> {'baud': 115200, 'timeout': 1.0, 'port': '/dev/ttyUSB0', 'parity': 'N'}

# Cách B: Toán tử cập nhật tại chỗ |= (Tương đương base_cfg.update(override_cfg))
base_cfg |= override_cfg

```

### 2.4. Đối tượng Khung nhìn Động (`Dictionary View Objects`)

Các phương thức `d.keys()`, `d.values()`, và `d.items()` **không** trả về một `list` tĩnh, mà trả về một **View Object động** kết nối trực tiếp với vùng nhớ của `dict`:

* Khi `dict` thay đổi dữ liệu, đối tượng View tự động phản ánh thay đổi đó ngay lập tức mà không tốn RAM sao chép.
* **Bẫy sửa đổi khi đang duyệt:** Tuyệt đối không thêm hoặc xóa `key` của `dict` bên trong vòng lặp `for k in d:` (sẽ báo lỗi `RuntimeError: dictionary changed size during iteration`). Muốn xóa khi đang duyệt, hãy lặp qua bản sao danh sách khóa: `for k in list(d.keys()):`.

### 2.5. `Dictionary Comprehension` (Tạo từ điển siêu tốc)

Cú pháp: `{key_expr : val_expr for item in iterable if condition}`

```python
raw_readings = {"S1": 45.0, "S2": 88.5, "S3": -999.0, "S4": 92.1}

# 1. Lọc bỏ cảm biến lỗi (-999.0) và chuyển đổi độ C sang độ F
valid_fahrenheit = {
    k: round(v * 1.8 + 32, 1)
    for k, v in raw_readings.items()
    if v != -999.0
}

# 2. Đảo ngược Key và Value (Chỉ dùng khi các Value là duy nhất và Hashable)
id_to_mac = {"ESP_01": "AA:BB:01", "ESP_02": "AA:BB:02"}
mac_to_id = {mac: dev_id for dev_id, mac in id_to_mac.items()}

```

---

## 3. Cấu trúc Dữ liệu `Set` & `Frozenset` Toàn diện

### 3.1. Bản chất & Quy tắc Khai báo `Set`

* `Set` là một tập hợp **không có thứ tự (Unordered)**, **tự động loại bỏ mọi phần tử trùng lặp**, và tra cứu thành viên `x in my_set` với tốc độ **$O(1)$**.
* **BẪY KHAI BÁO SET RỖNG KINH ĐIỂN:**
* `empty = {}` $\rightarrow$ Đây là **`Dictionary` rỗng**, KHÔNG phải `Set`!
* `empty_set = set()` $\rightarrow$ Bắt buộc dùng hàm `set()` để tạo tập hợp rỗng.



### 3.2. Các Phép toán Tập hợp Toán học (`Set Algebra`)

Cực kỳ lợi hại khi đối chiếu danh sách thiết bị đang kết nối với danh sách thiết bị trong cơ sở dữ liệu, hoặc lọc nhãn lớp (labels) trong bài toán AI:

```python
configured_sensors = {"S1", "S2", "S3", "S4", "S5"}
online_sensors     = {"S2", "S3", "S5", "S6"}

# 1. Phép Hợp (Union: | hoặc .union()) -> Tất cả cảm biến xuất hiện ở ít nhất 1 trong 2 tập
all_sensors = configured_sensors | online_sensors
# -> {'S1', 'S2', 'S3', 'S4', 'S5', 'S6'}

# 2. Phép Giao (Intersection: & hoặc .intersection()) -> Cảm biến vừa cấu hình vừa đang online
active_valid = configured_sensors & online_sensors
# -> {'S2', 'S3', 'S5'}

# 3. Phép Hiệu (Difference: - hoặc .difference()) -> Có trong cấu hình NHƯNG đang mất kết nối (Offline!)
offline_sensors = configured_sensors - online_sensors
# -> {'S1', 'S4'}

# 4. Hiệu đối xứng (Symmetric Difference: ^ hoặc .symmetric_difference()) -> Chỉ nằm ở 1 trong 2 bên (Lệch cấu hình)
mismatched = configured_sensors ^ online_sensors
# -> {'S1', 'S4', 'S6'}

# 5. Kiểm tra tập con / tập cha / rời nhau (Trả về bool)
print({"S2", "S3"} <= configured_sensors)        # True (issubset - tập con)
print(configured_sensors.isdisjoint({"S8", "S9"})) # True (không có phần tử chung nào)

```

### 3.3. Các Phương thức Sửa đổi trên `Set` & `frozenset`

* `s.add(x)`: Thêm phần tử `x` (nếu đã có thì không làm gì).
* `s.update(iterable)`: Thêm nhiều phần tử từ một `list`/`tuple`/`set` khác.
* `s.remove(x)`: Xóa `x` — **báo lỗi `KeyError` nếu `x` không tồn tại**.
* `s.discard(x)`: Xóa `x` — **an toàn tuyệt đối, không báo lỗi nếu `x` không tồn tại** (luôn ưu tiên dùng `.discard()` thay cho `.remove()`).
* `s.pop()`: Xóa và trả về một phần tử bất kỳ (lỗi `KeyError` nếu set rỗng).
* **`frozenset(iterable)`:** Phiên bản **bất biến (Immutable)** của `set`. Không thể thêm/xóa phần tử sau khi tạo, nhờ đó có thể dùng làm `key` của `Dictionary` hoặc phần tử bên trong một `Set` khác.
* **`Set Comprehension`:** `{x.strip().upper() for x in raw_tags}` (lọc trùng và chuẩn hóa dữ liệu trong 1 dòng).

---

## 4. Bộ Công cụ Mở rộng Chuyên nghiệp từ Thư viện Chuẩn `collections`

Khi lập trình hệ thống thực tế, kỹ sư Python ít khi tự viết vòng lặp kiểm tra `if key not in dict:` thủ công mà dùng 2 lớp tích hợp sẵn cực mạnh sau:

### 4.1. `collections.defaultdict` (Tự động khởi tạo giá trị mặc định khi gặp khóa mới)

* Giải quyết triệt để lỗi `KeyError` khi gom nhóm dữ liệu cảm biến theo từng khu vực hoặc từng mã lỗi:

```python
from collections import defaultdict

# Tự động tạo một list rỗng [] cho bất kỳ key nào lần đầu xuất hiện
logs_by_sensor = defaultdict(list)

stream = [("S1", 45.0), ("S2", 80.1), ("S1", 46.2), ("S1", 89.5), ("S2", 82.0)]
for sensor_id, temp in stream:
    logs_by_sensor[sensor_id].append(temp)  # Không cần kiểm tra if sensor_id not in logs_by_sensor!

print(dict(logs_by_sensor))
# -> {'S1': [45.0, 46.2, 89.5], 'S2': [80.1, 82.0]}

```

### 4.2. `collections.Counter` (Bộ đếm tần suất siêu tốc viết bằng C)

* Đếm số lần xuất hiện của mọi phần tử trong `list`/`str` chỉ bằng 1 dòng lệnh và tìm top các sự kiện phổ biến nhất:

```python
from collections import Counter

error_codes = ["E01", "E02", "E01", "E04", "E01", "E02", "E01"]
counts = Counter(error_codes)

print(counts["E01"])            # 4
print(counts["E99"])            # 0 (Không bao giờ báo KeyError với key lạ!)
print(counts.most_common(2))    # Lấy top 2 lỗi xuất hiện nhiều nhất: [('E01', 4), ('E02', 2)]

```

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part07_dictionary_and_set_deep_dive.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 07 dictionary, set algebra, hash tables and collections" && git push

```
