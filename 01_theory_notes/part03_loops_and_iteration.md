# PHẦN 3: VÒNG LẶP CHUYÊN SÂU & CƠ CHẾ LẶP TRONG PYTHON (`LOOPS & ITERATION PROTOCOL`)

## 1. Bản chất Lặp trong Python: `Iterable` vs `Iterator`

Khác với C/C++ (nơi vòng lặp `for` chỉ là một biến đếm số học `for (int i = 0; i < n; i++)`), vòng lặp `for` trong Python hoạt động dựa trên **Giao thức Lặp (Iterator Protocol)**:

* **`Iterable` (Đối tượng có thể lặp qua):** Là bất kỳ đối tượng nào có khả năng trả về từng phần tử một (ví dụ: `list`, `tuple`, `str`, `dict`, `set`, `range`, đối tượng file). Về mặt kỹ thuật, một `Iterable` sở hữu phương thức ẩn `__iter__()`.
* **`Iterator` (Trình lặp / Con trỏ trạng thái):** Là đối tượng thực sự ghi nhớ vị trí hiện tại trong quá trình duyệt và trả về phần tử tiếp theo mỗi khi gọi hàm `next()`. Khi hết phần tử, nó phát ra tín hiệu ngoại lệ `StopIteration` để báo vòng lặp dừng lại.
* **Cơ chế đánh giá lười (Lazy Evaluation):** Các đối tượng như `range(1_000_000_000)` hay `zip()` **không** tạo ra 1 tỷ số trong RAM cùng lúc. Chúng chỉ giữ công thức tính toán trong vài chục byte bộ nhớ và sinh ra từng số ngay tại thời điểm vòng lặp yêu cầu.

```python
sensors = ["S1", "S2", "S3"]
it = iter(sensors)      # Tạo Iterator từ Iterable
print(next(it))         # "S1"
print(next(it))         # "S2"
print(next(it))         # "S3"
# Gọi next(it) lần nữa sẽ phát sinh lỗi StopIteration

```

---

## 2. Vòng lặp `for` Toàn diện (`For Loops & Iteration Idioms`)

### 2.1. Cú pháp cơ bản & Hàm `range()` chuyên sâu

Cú pháp: `range(start, stop, step)` (luôn lấy từ `start` đến **`stop - 1`**, không bao giờ chạm tới `stop`).

* `range(5)` $\rightarrow$ `0, 1, 2, 3, 4`
* `range(2, 6)` $\rightarrow$ `2, 3, 4, 5`
* `range(0, 10, 2)` $\rightarrow$ `0, 2, 4, 6, 8` (bước nhảy dương)
* `range(10, 0, -2)` $\rightarrow$ `10, 8, 6, 4, 2` (bước nhảy âm — duyệt lùi)
* **Lưu ý kỹ thuật:** `step` bắt buộc là số nguyên khác `0` (nếu `step = 0` sẽ báo lỗi `ValueError`). Nếu `start >= stop` với `step > 0` (ví dụ `range(5, 2)`), `range` sẽ rỗng và vòng lặp không chạy lần nào (không báo lỗi).

### 2.2. Bốn Mẫu Duyệt Dữ liệu Chuẩn Pythonic (Thay thế `range(len(...))`)

Trong Python, việc viết `for i in range(len(arr)):` chỉ để lấy `arr[i]` được coi là **Anti-pattern** (chậm và khó đọc). Hãy dùng đúng 4 công cụ sau:

1. **Duyệt trực tiếp giá trị (Khi chỉ cần đọc phần tử):**
```python
temps = [36.5, 42.0, 85.5]
for t in temps:
    print(t)

```


2. **`enumerate(iterable, start=0)` (Khi cần ĐỒNG THỜI cả chỉ số index và giá trị):**
* Trả về từng cặp `(index, value)` ở mỗi bước lặp.
* Tham số `start=1` cực kỳ hữu ích khi đánh số thứ tự hiển thị cho người dùng hoặc số dòng trong file log.


```python
sensors = ["TEMP_01", "PRESS_02", "VIB_03"]
for idx, name in enumerate(sensors, start=1):
    print(f"Cam bien so {idx}: {name}")

```


3. **`zip(*iterables, strict=False)` (Khi cần duyệt SONG SONG nhiều danh sách cùng lúc):**
* Ghép từng phần tử tương ứng ở cùng vị trí từ nhiều danh sách thành các bộ `tuple`.
* **Cảnh báo độ dài lệch:** Mặc định `zip()` sẽ **dừng lại ngay khi danh sách ngắn nhất kết thúc** (bỏ qua các phần tử thừa của danh sách dài hơn). Từ Python 3.10+, thêm `strict=True` để ép báo lỗi `ValueError` nếu các danh sách không bằng độ dài nhau (rất quan trọng khi ghép dữ liệu cảm biến với nhãn thời gian).


```python
timestamps = ["10:00", "10:01", "10:02"]
temps = [45.0, 46.2, 88.5]
statuses = ["OK", "OK", "OVERHEAT"]

for time, temp, status in zip(timestamps, temps, statuses, strict=True):
    print(f"[{time}] Nhiet do: {temp}C -> {status}")

```


4. **`reversed(seq)` (Duyệt ngược từ cuối về đầu mà không tạo bản sao tốn RAM):**
```python
readings = [10, 20, 30, 40]
for val in reversed(readings):  # In ra: 40, 30, 20, 10
    print(val)

```



---

## 3. Vòng lặp `while` Toàn diện (`While Loops`)

### 3.1. Khi nào bắt buộc dùng `while` thay vì `for`?

* Khi số lần lặp phụ thuộc vào trạng thái động bên ngoài (đọc gói tin từ cổng Serial/UART, chờ tín hiệu phản hồi từ phần cứng, thuật toán hội tụ trong AI cho đến khi sai số `< 1e-6`).

### 3.2. Ba mẫu thiết kế vòng lặp `while` kinh điển

```python
# Mẫu 1: Vòng lặp có điều kiện dừng chuẩn (Sentinel-controlled Loop)
retry_count = 0
MAX_RETRIES = 3
connected = False

while not connected and retry_count < MAX_RETRIES:
    print(f"Dang thu ket noi lan {retry_count + 1}...")
    retry_count += 1

# Mẫu 2: Vòng lặp vô tận có kiểm soát (Event Loop trong hệ thống Nhúng/IoT)
while True:
    raw_cmd = input("Nhap lenh dieu khien (hoac 'EXIT' de thoat): ").strip()
    if raw_cmd == "EXIT":
        break
    if not raw_cmd:     # Bỏ qua nếu người dùng bấm Enter trống
        continue
    print(f"Thuc thi lenh: {raw_cmd}")

# Mẫu 3: Kết hợp Toán tử Hải mã := (Python 3.8+) - Gọn và sạch nhất
while (line := input("Du lieu cam bien: ").strip()) != "END":
    print(f"Da nhan: {line}")

```

---

## 4. Điều khiển Luồng Lặp & Mệnh đề `else` Đặc biệt trong Vòng lặp

### 4.1. `break` vs `continue` vs `pass`

* **`break`**: Phá vỡ và thoát ngay lập tức khỏi **vòng lặp gần nhất chứa nó** (nếu có 2 vòng lặp lồng nhau, `break` ở vòng trong chỉ thoát khỏi vòng trong, vòng ngoài vẫn chạy tiếp).
* **`continue`**: Ngắt ngang lượt lặp hiện tại, bỏ qua toàn bộ code phía dưới `continue`, quay thẳng lên đầu vòng lặp để bắt đầu lượt tiếp theo.
* **`pass`**: Không làm gì cả, chỉ là câu lệnh rỗng giữ đúng cấu trúc cú pháp.

### 4.2. Mệnh đề `for ... else` và `while ... else` (Tính năng độc quyền của Python)

Rất nhiều người học Python bị hiểu nhầm từ khóa `else` ở đây. Hãy nhớ quy tắc vàng:

* Khối `else` gắn với vòng lặp **CHỈ CHẠY KHI VÒNG LẶP KẾT THÚC TỰ NHIÊN (không bị ngắt giữa chừng bởi lệnh `break`)**.
* Nếu vòng lặp bị thoát ra do gặp `break`, khối `else` sẽ **bị bỏ qua hoàn toàn**.
* **Ứng dụng thực tế:** Tìm kiếm phần tử lỗi hoặc kiểm tra số nguyên tố mà **không cần tạo thêm biến cờ `found = False**`.

```python
sensor_ids = ["S1", "S2", "S3", "S4"]
target = "S9"

for s_id in sensor_ids:
    if s_id == target:
        print(f"Da tim thay cam bien {target}!")
        break
else:
    # Chỉ chạy vào đây nếu duyệt hết cả danh sách mà KHÔNG gặp lệnh break nào
    print(f"Loi: Khong tim thay cam bien {target} trong he thong!")

```

---

## 5. Vòng lặp Lồng nhau (`Nested Loops`) & Cách Thoát Đa tầng

### 5.1. Duyệt ma trận / dữ liệu đa chiều

```python
# Ma trận 3x3 (3 hàng, 3 cột)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row_idx, row in enumerate(matrix):
    for col_idx, val in enumerate(row):
        print(f"Phan tu [{row_idx}][{col_idx}] = {val}")

```

### 5.2. Kỹ thuật thoát khỏi nhiều vòng lặp lồng nhau cùng lúc

Python không có lệnh `break 2` như một số ngôn ngữ khác. Để thoát ngay lập tức khỏi 2–3 vòng lặp lồng nhau khi tìm thấy lỗi nghiêm trọng, cách sạch nhất là **đóng gói vào một hàm và dùng `return**`:

```python
def find_critical_error(grid):
    for r_idx, row in enumerate(grid):
        for c_idx, val in enumerate(row):
            if val == -999:
                return (r_idx, c_idx)  # Thoát thẳng ra khỏi cả 2 vòng lặp và trả về tọa độ
    return None

```

---

## 6. Năm Quy tắc Tối ưu Hiệu năng & Bẫy Chết người trong Vòng lặp

1. **Bẫy sửa đổi danh sách đang duyệt (Mutating List While Iterating):**
* **TUYỆT ĐỐI KHÔNG** dùng `.remove()` hay `del` trên chính danh sách đang chạy vòng lặp `for`. Khi xóa 1 phần tử, toàn bộ chỉ số phía sau bị dồn lên khiến vòng lặp bỏ sót phần tử kế tiếp.
* **Cách đúng:** Tạo danh sách mới để chứa các phần tử hợp lệ, hoặc duyệt trên bản sao `for x in data[:]:`.


```python
# SAI (Sẽ bỏ sót phần tử nếu có 2 số -999 đứng cạnh nhau):
# for x in data:
#     if x == -999: data.remove(x)

# ĐÚNG:
clean_data = [x for x in data if x != -999]

```


2. **Đưa các phép tính bất biến ra ngoài vòng lặp (Loop-Invariant Code Motion):**
* Không bao giờ gọi `max(data)`, `min(data)`, `sum(data)`, `len(data)` hoặc tính các hằng số bên trong thân vòng lặp nếu `data` không thay đổi. Hãy tính 1 lần ở ngoài và lưu vào biến.


3. **Ưu tiên hàm C-level tích hợp thay vì vòng lặp Python thuần:**
* Dùng `sum(nums)` thay vì tự viết vòng lặp cộng dồn.
* Dùng `any(x > 80 for x in temps)` (trả về `True` ngay khi gặp phần tử đầu tiên thỏa mãn — có đoản mạch!) và `all(x > 0 for x in temps)` (trả về `True` nếu tất cả thỏa mãn).


4. **Tránh cộng chuỗi bằng `+=` bên trong vòng lặp lớn:**
* Vì `str` là bất biến (Immutable), mỗi lần viết `result += line` trong vòng lặp 10.000 lần, Python phải cấp phát vùng nhớ mới và copy toàn bộ chuỗi cũ sang (độ phức tạp $O(n^2)$).
* **Cách chuẩn:** Gom từng đoạn chuỗi vào một `list`, sau đó ghép lại một lần duy nhất ở cuối bằng `"".join(parts)` (độ phức tạp $O(n)$).


5. **Kiểm soát điều kiện biên của chỉ số (`Off-by-one Errors`):**
* Khi truy cập `arr[i + 1]`, điểm dừng của `range` bắt buộc là `len(arr) - 1`.
* Khi truy cập `arr[i - 1]`, điểm bắt đầu của `range` bắt buộc là `1`.



---

**Thao tác lưu kho ngay bây giờ:**

1. Mở file `01_theory_notes/part03_loops_and_iteration.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: add part 03 loops, iterator protocol and optimization" && git push

```
