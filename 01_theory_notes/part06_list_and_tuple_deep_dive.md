# PHẦN 6: CẤU TRÚC DỮ LIỆU `LIST` & `TUPLE` CHUYÊN SÂU (`DYNAMIC ARRAYS, COMPREHENSIONS & MEMORY MODEL`)

## 1. Bản chất Bộ nhớ & Độ phức tạp Thuật toán (`Internals & Big-O`)

### 1.1. Kiến trúc `List` bên dưới CPython (Mảng con trỏ động — Dynamic Pointer Array)

* Khác với mảng tĩnh trong C/C++ (nơi các giá trị nằm sát nhau trực tiếp trong RAM), một `list` trong Python thực chất là một **mảng liên tục các con trỏ (64-bit pointers)**, mỗi con trỏ trỏ tới một đối tượng độc lập nằm rải rác trên vùng nhớ Heap. Nhờ vậy, `list` có thể chứa hỗn hợp nhiều kiểu dữ liệu khác nhau (`[1, "TEMP", 3.14, [True]]`).
* **Cơ chế Cấp phát Dư (Over-allocation):** Khi tạo `list` và gọi `.append()`, Python cấp phát sẵn thêm một khoảng trống dự phòng trong RAM. Khi đầy, nó tự động xin cấp phát vùng nhớ mới lớn hơn (tăng trưởng theo cấp số nhân ~1.125x) và chép các con trỏ sang.
* **Bảng Độ phức tạp Thời gian (Time Complexity — Big-O) bắt buộc phải thuộc:**

| Thao tác | Cú pháp | Độ phức tạp | Lý do kỹ thuật |
| --- | --- | --- | --- |
| Truy cập theo chỉ số | `lst[i]` | **$O(1)$** | Tính thẳng địa chỉ con trỏ thứ $i$ bằng phép cộng bộ nhớ |
| Gán đè tại chỉ số | `lst[i] = x` | **$O(1)$** | Thay đổi trực tiếp con trỏ tại vị trí $i$ |
| Thêm vào cuối | `lst.append(x)` | **$O(1)$** *(amortized)* | Ghi vào ô trống dự phòng ở cuối mảng |
| Xóa ở cuối | `lst.pop()` | **$O(1)$** | Giảm kích thước mảng đi 1, không phải dịch chuyển phần tử |
| Chèn / Xóa ở đầu hoặc giữa | `lst.insert(0, x)`, `lst.pop(0)` | **$O(n)$** | Phải dịch chuyển toàn bộ $n$ con trỏ phía sau sang phải/trái |
| Tìm kiếm phần tử | `x in lst`, `lst.index(x)` | **$O(n)$** | Phải quét tuần tự từng phần tử từ đầu đến cuối |
| Sắp xếp | `lst.sort()`, `sorted(lst)` | **$O(n \log n)$** | Dùng thuật toán lai **Timsort** (kết hợp Merge Sort & Insertion Sort) |

> **Quy tắc hiệu năng phần cứng:** Nếu cần thêm/xóa liên tục ở **cả hai đầu** (làm hàng đợi FIFO / bộ đệm trượt Sliding Window cho luồng dữ liệu cảm biến tốc độ cao), **không dùng `list**`, hãy dùng `collections.deque` (thêm/xóa hai đầu đều đạt $O(1)$).

### 1.2. Kiến trúc `Tuple` (Mảng con trỏ tĩnh bất biến — Immutable Static Array)

* `Tuple` đặt trong ngoặc tròn `( )` (hoặc chỉ cần dấu phẩy: `t = 1, 2, 3`), **có thứ tự** nhưng **bất biến (Immutable)** — không có `.append()`, `.remove()`, `.sort()`, không thể gán đè `t[0] = 9`.
* **Tại sao phải dùng `Tuple` khi đã có `List`?**
1. **Tiết kiệm RAM & Khởi tạo nhanh hơn:** Vì kích thước cố định, Python không cần cấp phát vùng nhớ dự phòng và áp dụng cơ chế tái sử dụng bộ nhớ (Resource Caching) cho các tuple nhỏ.
2. **An toàn dữ liệu (Write-Protect):** Bảo vệ các hằng số cấu hình, tọa độ điểm ảnh `(x, y, width, height)`, hoặc gói tin đã giải mã khỏi bị vô tình sửa đổi trong quá trình truyền qua nhiều hàm.
3. **Làm khóa (`key`) cho `Dictionary` và phần tử của `Set`:** Vì bất biến nên `Tuple` có giá trị băm cố định (**Hashable** — miễn là mọi phần tử bên trong nó cũng bất biến), còn `List` thì không thể làm `key` của `Dictionary`.


* **Bẫy cú pháp Tuple 1 phần tử:**
* `x = (5)` $\rightarrow$ Kiểu `int` (Python coi dấu ngoặc đơn là ngoặc toán học).
* `x = (5,)` $\rightarrow$ Kiểu `tuple` (Bắt buộc phải có dấu phẩy ở cuối!).


* **Ngoại lệ về tính bất biến của Tuple:** Bản thân khung `Tuple` không đổi được con trỏ, nhưng nếu bên trong `Tuple` chứa một đối tượng `Mutable` (ví dụ `t = ("S1", [10, 20])`), bạn không thể thay thế cả danh sách `t[1] = []`, nhưng **vẫn sửa được nội dung bên trong danh sách đó** (`t[1].append(30)`).

---

## 2. Toàn bộ Phương thức Thao tác & Sắp xếp trên `List`

### 2.1. Thêm, Mở rộng, Xóa & Tìm kiếm

```python
readings = [42.0, 55.5, 42.0, 88.0]

# 1. Thêm & Mở rộng
readings.append(91.2)           # Thêm 1 phần tử vào cuối: [42.0, 55.5, 42.0, 88.0, 91.2]
readings.extend([12.0, 15.0])   # Nối từng phần tử của iterable vào cuối (khác với append([12.0, 15.0]) sẽ lồng list!)
readings.insert(1, 39.5)        # Chèn 39.5 vào trước index 1

# 2. Xóa phần tử
last_val = readings.pop()       # Xóa và trả về phần tử cuối cùng
second_val = readings.pop(1)    # Xóa và trả về phần tử tại index 1
readings.remove(42.0)           # Xóa giá trị 42.0 ĐẦU TIÊN tìm thấy từ trái sang (lỗi ValueError nếu không có)
del readings[0:2]               # Xóa một lát cắt phần tử theo index
readings.clear()                # Xóa sạch toàn bộ phần tử về [] (giữ nguyên địa chỉ RAM)

# 3. Thống kê & Tìm kiếm
nums = [10, 20, 10, 30, 10]
cnt = nums.count(10)            # Đếm số lần xuất hiện: 3
pos = nums.index(30)            # Trả về index đầu tiên của 30: 3 (lỗi ValueError nếu không thấy)
pos_from_2 = nums.index(10, 1)  # Tìm số 10 bắt đầu từ index 1 trở đi -> 2

```

### 2.2. Sắp xếp Chuyên sâu: `list.sort()` vs `sorted()`

Cả hai đều dùng thuật toán **Timsort** — đảm bảo tính **ổn định (Stable Sort: các phần tử có khóa bằng nhau giữ nguyên thứ tự tương đối ban đầu)**.

* **`list.sort(key=None, reverse=False)`:** Sắp xếp **trực tiếp tại chỗ (In-place)** làm thay đổi danh sách gốc và **trả về `None**` (không tốn thêm RAM cho danh sách mới).
* **`sorted(iterable, key=None, reverse=False)`:** Nhận vào bất kỳ `Iterable` nào (`list`, `tuple`, `str`, `dict`, `set`), tạo ra một **`list` mới đã sắp xếp** và giữ nguyên dữ liệu gốc.

**Sắp xếp đa tiêu chí bằng tham số `key=`:**

```python
sensors = [
    {"id": "S3", "zone": "B", "temp": 85.0},
    {"id": "S1", "zone": "A", "temp": 85.0},
    {"id": "S2", "zone": "A", "temp": 92.0},
]

# Sắp xếp ưu tiên 1: theo 'zone' tăng dần (A -> B)
# Sắp xếp ưu tiên 2 (nếu cùng zone): theo 'temp' GIẢM dần (dùng dấu trừ -s["temp"])
ranked = sorted(sensors, key=lambda s: (s["zone"], -s["temp"]))
# Kết quả: S2 (A, 92.0) -> S1 (A, 85.0) -> S3 (B, 85.0)

```

---

## 3. Cơ chế Sao chép Bộ nhớ: Tham chiếu vs Shallow Copy vs Deep Copy

Đây là nguồn gốc của hàng loạt lỗi ngầm nghiêm trọng khi xử lý ma trận, cấu hình hoặc danh sách `Dictionary`:

1. **Gán nhãn tham chiếu (`b = a`):** Không copy gì cả; `a` và `b` là hai tên gọi của cùng một danh sách.
2. **Sao chép nông (`Shallow Copy`: `b = a.copy()`, `b = a[:]`, `b = list(a)`):**
* Tạo ra một khung `list` mới ở vùng nhớ mới, **nhưng bên trong vẫn chứa các con trỏ trỏ tới các phần tử con cũ**.
* Nếu `a` chỉ chứa số nguyên/chuỗi (`[1, 2, 3]`): `a.copy()` hoàn toàn độc lập.
* Nếu `a` là danh sách lồng nhau (`[[1, 2], [3, 4]]` hoặc `[{"temp": 50}]`): sửa phần tử bên trong danh sách con ở `b` (`b[0][0] = 99`) **vẫn làm hỏng dữ liệu của `a`!**


3. **Sao chép sâu (`Deep Copy`: `import copy; b = copy.deepcopy(a)`):**
* Đệ quy sao chép toàn bộ từ khung ngoài cùng đến từng phần tử con sâu nhất sang vùng nhớ hoàn toàn mới. Hai biến độc lập 100%.



```python
import copy

matrix_a = [[1, 2], [3, 4]]
shallow_b = matrix_a.copy()
deep_c = copy.deepcopy(matrix_a)

shallow_b[0][0] = 999
print(matrix_a)     # [[999, 2], [3, 4]] -> Bị thay đổi theo shallow_b!
print(deep_c)       # [[1, 2], [3, 4]]   -> An toàn tuyệt đối!

```

---

## 4. `List Comprehension` & `Generator Expression` Toàn diện

### 4.1. Cú pháp `List Comprehension` (Tạo danh sách tốc độ C)

Nhanh hơn vòng lặp `for` + `.append()` truyền thống khoảng 20–30% vì tránh được chi phí gọi phương thức Python ở mỗi bước lặp.

* **Dạng 1: Biến đổi đơn thuần (Mapping)**
`[bieu_thuc for item in iterable]`
* **Dạng 2: Lọc dữ liệu (Filtering — `if` đứng sau `for`)**
`[bieu_thuc for item in iterable if dieu_kien]`
* **Dạng 3: Rẽ nhánh biến đổi giá trị (`if-else` đứng trước `for`)**
`[gia_tri_dung if dieu_kien else gia_tri_sai for item in iterable]`

```python
raw_temps = [35.0, -999.0, 88.5, 42.0, -999.0, 95.0]

# Lọc bỏ giá trị nhiễu -999.0 và làm tròn số nguyên
valid_temps = [int(t) for t in raw_temps if t != -999.0]
# -> [35, 88, 42, 95]

# Gắn nhãn trạng thái cho từng mẫu đo hợp lệ
labels = ["ALARM" if t > 80 else "OK" for t in valid_temps]
# -> ['OK', 'ALARM', 'OK', 'ALARM']

```

### 4.2. `List Comprehension` Lồng nhau (Nested Comprehension — Làm phẳng ma trận)

* **Quy tắc đọc thứ tự vòng lặp:** Viết theo đúng thứ tự từ trái sang phải giống hệt như viết vòng lặp `for` lồng nhau từ ngoài vào trong:
```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Làm phẳng (Flatten) ma trận 2D thành mảng 1D:
flat = [val for row in matrix for val in row]
# -> [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Tạo ma trận 3x4 toàn số 0 chuẩn xác (Bẫy: KHÔNG dùng [[0]*4]*3 vì sẽ copy chung tham chiếu hàng!)
zeros = [[0 for _ in range(4)] for _ in range(3)]

```



### 4.3. `Generator Expression` (Biểu thức sinh lười — Tiết kiệm 99% RAM)

* Chỉ cần thay ngoặc vuông `[...]` thành ngoặc tròn `(...)`:
* `[x**2 for x in range(10_000_000)]` $\rightarrow$ Tạo ngay danh sách 10 triệu số trong RAM (tốn ~80 MB RAM).
* `(x**2 for x in range(10_000_000))` $\rightarrow$ Trả về một `Generator` (tốn ~200 Bytes RAM), chỉ tính toán từng giá trị khi vòng lặp `for` hoặc hàm `sum()`, `max()`, `any()` yêu cầu.



---

## 5. `Tuple Unpacking` Mở rộng & `namedtuple`

### 5.1. Giải nén mở rộng với toán tử sao `*` (Extended Iterable Unpacking — PEP 3132)

Dùng khi bóc tách một gói tin có phần đầu, phần đuôi cố định và phần dữ liệu ở giữa có độ dài thay đổi:

```python
packet = ["HEADER_V2", 45.1, 45.3, 46.0, 88.2, "CHECKSUM_9F"]

header, *readings, checksum = packet
# header   -> "HEADER_V2"
# readings -> [45.1, 45.3, 46.0, 88.2] (luôn gom phần còn lại thành một list)
# checksum -> "CHECKSUM_9F"

# Bỏ qua các phần tử không quan tâm bằng dấu gạch dưới *_
first_val, second_val, *_ = readings

```

### 5.2. `collections.namedtuple` (Tuple có tên trường như Object nhẹ)

Giúp truy xuất phần tử của `Tuple` bằng tên thuộc tính (`point.x`) thay vì chỉ số khô khan (`point[0]`), trong khi vẫn giữ nguyên sự nhẹ nhàng và tính bất biến của `Tuple`:

```python
from collections import namedtuple

SensorPacket = namedtuple("SensorPacket", ["sensor_id", "temp", "voltage"])

pkt = SensorPacket(sensor_id="TEMP_01", temp=84.5, voltage=3.3)
print(pkt.sensor_id, pkt.temp)  # TEMP_01 84.5 (Đọc cực kỳ rõ nghĩa!)
print(pkt[1])                   # 84.5 (Vẫn truy xuất theo index như tuple thường)

```

---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part06_list_and_tuple_deep_dive.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 06 list and tuple internals, comprehensions and copy model" && git push

```
