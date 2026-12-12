# PHẦN 10: LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG TOÀN DIỆN (`OOP, DUNDER METHODS, @PROPERTY, ABC & @DATACLASS`)

## 1. Bản chất Kỹ thuật của `Class`, `Object` & Con trỏ `self`

### 1.1. Tại sao phải dùng OOP trong Hệ thống Kỹ thuật & AI?

* Khi hệ thống chỉ có 1 cảm biến, dùng biến rời và hàm (`def`) là đủ. Nhưng khi phải quản lý **50 trạm cảm biến khác nhau** (nhiệt độ, rung động, áp suất), mỗi trạm có ngưỡng cảnh báo riêng, bộ đệm lịch sử riêng và giao thức kết nối riêng, việc truyền hàng chục biến rời rạc qua lại giữa các hàm sẽ gây rối loạn toàn bộ hệ thống.
* **OOP (Object-Oriented Programming)** gom **Dữ liệu (Attributes — Thuộc tính)** và **Hành vi xử lý dữ liệu đó (Methods — Phương thức)** vào bên trong một thực thể thống nhất gọi là **Đối tượng (Object)** được đúc ra từ một bản thiết kế gốc gọi là **Lớp (Class)**.

### 1.2. Chu trình Khởi tạo Đối tượng (`__new__` $\rightarrow$ `__init__`) & Tham số `self`

* Khi gọi `s1 = Sensor("TEMP_01", 80.0)`:
1. Python gọi phương thức ngầm `__new__()` để cấp phát một vùng nhớ trống trên Heap cho đối tượng mới.
2. Python tự động truyền địa chỉ vùng nhớ vừa tạo đó vào tham số đầu tiên của hàm `__init__(self, ...)` và thực thi hàm này để nạp các thuộc tính ban đầu.


* **Bản chất của `self`:** `self` **không phải từ khóa của Python** (dù theo quy ước PEP 8 luôn đặt tên là `self`), mà là **biến tham chiếu trỏ tới chính bản thân đối tượng đang gọi phương thức đó**. Khi viết `s1.read_data()`, Python ngầm dịch thành `Sensor.read_data(s1)`.

---

## 2. Phân biệt 3 Loại Thuộc tính & 3 Loại Phương thức trong `Class`

### 2.1. `Instance Attribute` vs `Class Attribute`

* **`Instance Attribute` (Thuộc tính thực thể):** Khai báo bên trong `__init__` gắn với `self.` (`self.sensor_id`, `self.readings`). Mỗi đối tượng sở hữu một bản sao độc lập trong RAM.
* **`Class Attribute` (Thuộc tính lớp):** Khai báo trực tiếp bên trong `class`, nằm ngoài mọi hàm. **Dùng chung một vùng nhớ duy nhất** cho tất cả các đối tượng được tạo ra từ lớp đó (dùng làm hằng số chung hoặc đếm tổng số đối tượng đã khởi tạo).
* *Bẫy kỹ thuật:* Đọc `s1.protocol` sẽ tìm ở `s1` trước, không thấy thì lấy từ `Class`. Nhưng nếu gán `s1.protocol = "SPI"`, Python **không sửa** `Class Attribute` mà tạo ra một `Instance Attribute` mới che khuất thuộc tính lớp trên riêng `s1`! Muốn sửa `Class Attribute`, bắt buộc gọi qua tên lớp: `Sensor.protocol = "SPI"`.



### 2.2. Ba loại Phương thức: `Instance Method`, `@classmethod`, `@staticmethod`

```python
class Sensor:
    # Class Attribute (Dùng chung cho mọi cảm biến)
    protocol: str = "MQTT_V5"
    total_sensors: int = 0

    def __init__(self, sensor_id: str, threshold: float) -> None:
        # Instance Attributes (Riêng biệt cho từng cảm biến)
        self.sensor_id = sensor_id
        self.threshold = threshold
        Sensor.total_sensors += 1

    # 1. Instance Method: Tham số đầu tiên là 'self' -> Thao tác với dữ liệu của từng đối tượng cụ thể
    def is_overheat(self, current_temp: float) -> bool:
        return current_temp > self.threshold

    # 2. Class Method (@classmethod): Tham số đầu tiên là 'cls' (chính bản thân Class Sensor)
    # Ứng dụng số 1: Tạo các "Factory Constructor" để khởi tạo đối tượng từ nhiều định dạng dữ liệu khác nhau!
    @classmethod
    def from_config_string(cls, config_str: str) -> "Sensor":
        # Ví dụ config_str = "TEMP_01:85.5"
        s_id, thresh = config_str.split(":")
        return cls(s_id.strip(), float(thresh))

    # 3. Static Method (@staticmethod): KHÔNG có 'self' lẫn 'cls'
    # Thực chất là một hàm tiện ích thông thường được đặt gọn vào bên trong namespace của Class vì có liên quan về mặt logic
    @staticmethod
    def celsius_to_fahrenheit(celsius: float) -> float:
        return (celsius * 1.8) + 32.0

# Cách sử dụng cả 3 loại phương thức:
s1 = Sensor("S1", 80.0)
s2 = Sensor.from_config_string("S2:95.0")       # Gọi @classmethod trực tiếp qua tên Class
print(Sensor.celsius_to_fahrenheit(100.0))      # Gọi @staticmethod trực tiếp qua tên Class -> 212.0
print(Sensor.total_sensors)                     # 2

```

---

## 3. Bốn Trụ cột của Lập trình Hướng đối tượng (`4 Pillars of OOP`)

### 3.1. Tính Đóng gói (`Encapsulation`) & Quy ước Truy cập (`Public`, `Protected`, `Private`)

Python không có từ khóa khóa cứng `private` như C++/Java ("We are all consenting adults here"), mà kiểm soát quyền truy cập bằng quy ước dấu gạch dưới và cơ chế **Name Mangling**:

1. **`name` (Public):** Truy cập tự do từ mọi nơi.
2. **`_name` (Protected — 1 dấu gạch dưới ở đầu):** Quy ước nội bộ dành cho lập trình viên: *"Đây là biến/hàm nội bộ của Class hoặc lớp con, bên ngoài không nên tự ý sửa trực tiếp"*.
3. **`__name` (Private — 2 dấu gạch dưới ở đầu, không có 2 gạch dưới ở cuối):** Kích hoạt cơ chế **Name Mangling** — Python tự động đổi tên biến bên trong RAM thành `_TenClass__name` nhằm ngăn chặn việc vô tình ghi đè biến ở các lớp con kế thừa.

### 3.2. Decorator `@property` (Getter & Setter Chuẩn Pythonic)

Thay vì viết các hàm kiểu Java `get_temp()` và `set_temp(val)`, Python dùng `@property` để biến một phương thức kiểm tra hợp lệ thành giao diện truy xuất giống hệt một thuộc tính thông thường:

```python
class MotorController:
    def __init__(self, max_rpm: int) -> None:
        self._max_rpm = max_rpm
        self._current_rpm = 0

    @property
    def rpm(self) -> int:
        """Getter: Cho phép đọc motor.rpm như đọc biến thường."""
        return self._current_rpm

    @rpm.setter
    def rpm(self, value: int) -> None:
        """Setter: Tự động chạy mỗi khi viết motor.rpm = value để bảo vệ an toàn phần cứng!"""
        if not (0 <= value <= self._max_rpm):
            raise ValueError(f"Toc do {value} RPM vuot gioi han an toan [0, {self._max_rpm}]!")
        self._current_rpm = value

motor = MotorController(max_rpm=3000)
motor.rpm = 1500            # Tự động kích hoạt hàm @rpm.setter
print(motor.rpm)            # Tự động kích hoạt hàm @property -> 1500
# motor.rpm = 5000          # Lập tức ném lỗi ValueError bảo vệ động cơ!

```

### 3.3. Tính Kế thừa (`Inheritance`), `super()` & Thứ tự Tìm kiếm Phương thức (`MRO`)

* Cho phép lớp con (`Subclass`) tái sử dụng toàn bộ thuộc tính và phương thức của lớp cha (`Base Class / Superclass`), đồng thời mở rộng hoặc ghi đè (`Override`) hành vi riêng.
* **`super()`:** Gọi phương thức của lớp cha theo đúng chuỗi **MRO (Method Resolution Order — giải thuật C3 Linearization)**, cực kỳ quan trọng để đảm bảo `__init__` của lớp cha luôn được chạy đầy đủ.

```python
class BaseSensor:
    def __init__(self, sensor_id: str, zone: str) -> None:
        self.sensor_id = sensor_id
        self.zone = zone

    def read(self) -> float:
        raise NotImplementedError("Lop con bat buoc phai cai dat phuong thuc read()")

class TemperatureSensor(BaseSensor):
    def __init__(self, sensor_id: str, zone: str, offset: float = 0.0) -> None:
        super().__init__(sensor_id, zone)  # Gọi __init__ của BaseSensor để khởi tạo sensor_id và zone
        self.offset = offset

    # Ghi đè (Override) phương thức read() của lớp cha
    def read(self) -> float:
        raw_hardware_val = 45.2            # Giả lập đọc từ thanh ghi phần cứng
        return raw_hardware_val + self.offset

```

### 3.4. Tính Đa hình (`Polymorphism`) & Duck Typing

* Trong Python, tính đa hình hoạt động tự nhiên qua triết lý **Duck Typing** (*"Nếu một vật đi như vịt và kêu như vịt, thì nó là con vịt"*): Không quan tâm đối tượng thuộc lớp nào, miễn là nó có phương thức `.read()` thì vòng lặp đều gọi được thống nhất:
```python
# Danh sách chứa hỗn hợp nhiều loại cảm biến khác nhau (Nhiệt độ, Rung động, Áp suất)
all_sensors: list[BaseSensor] = [
    TemperatureSensor("T1", "Zone_A", offset=-0.5),
    TemperatureSensor("T2", "Zone_B", offset=0.2),
]

for sensor in all_sensors:
    print(f"{sensor.sensor_id}: {sensor.read()}") # Tự động gọi đúng hàm read() của từng loại!

```



### 3.5. Tính Trừu tượng (`Abstraction` với Module `abc`)

* Dùng `ABC` (Abstract Base Class) và `@abstractmethod` để tạo ra một **"bản hợp đồng kỹ thuật bắt buộc"**: ngăn không cho phép khởi tạo trực tiếp lớp cha trừu tượng và ép buộc mọi lớp con kế thừa phải cài đặt đầy đủ các phương thức cốt lõi (nếu thiếu sẽ báo lỗi `TypeError` ngay lúc khởi tạo đối tượng).

```python
from abc import ABC, abstractmethod

class EdgeDevice(ABC):
    @abstractmethod
    def connect(self) -> bool:
        pass

    @abstractmethod
    def disconnect(self) -> None:
        pass

```

---

## 4. Hệ thống Phương thức Đặc biệt (`Dunder / Magic Methods`)

Các phương thức bắt đầu và kết thúc bằng 2 dấu gạch dưới (`__...__`) cho phép đối tượng tự định nghĩa của bạn hòa nhập hoàn toàn với cú pháp gốc của Python (`print()`, `+`, `==`, `<`, `len()`, `[]`, gọi như hàm `()`):

```python
class SensorBuffer:
    def __init__(self, sensor_id: str, samples: list[float]) -> None:
        self.sensor_id = sensor_id
        self.samples = samples

    # 1. __repr__: Chuỗi biểu diễn dành cho LẬP TRÌNH VIÊN (khi debug, in list chứa object)
    # Chuẩn PEP: Nên trả về chuỗi trông giống như câu lệnh tạo lại chính đối tượng đó
    def __repr__(self) -> str:
        return f"SensorBuffer(sensor_id={self.sensor_id!r}, samples={self.samples!r})"

    # 2. __str__: Chuỗi hiển thị thân thiện dành cho NGƯỜI DÙNG CUỐI khi gọi print(obj) hoặc f"{obj}"
    def __str__(self) -> str:
        return f"[{self.sensor_id}] {len(self.samples)} mau du lieu"

    # 3. __len__: Cho phép gọi hàm len(buffer)
    def __len__(self) -> int:
        return len(self.samples)

    # 4. __getitem__: Cho phép truy cập chỉ số & cắt lát như list: buffer[0], buffer[-1], buffer[1:3]
    def __getitem__(self, index: int | slice):
        return self.samples[index]

    # 5. __eq__: Định nghĩa phép so sánh bằng (buf1 == buf2)
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SensorBuffer):
            return NotImplemented
        return self.sensor_id == other.sensor_id and self.samples == other.samples

    # 6. __call__: Biến đối tượng thành Callable — có thể gọi như một hàm: buffer(85.5)
    # (Cực kỳ phổ biến trong PyTorch khi gọi model(input_tensor)!)
    def __call__(self, new_sample: float) -> None:
        self.samples.append(new_sample)

buf = SensorBuffer("TEMP_01", [40.0, 42.5])
buf(45.0)               # Gọi __call__ -> thêm 45.0 vào samples
print(buf)              # Gọi __str__  -> [TEMP_01] 3 mau du lieu
print(len(buf))         # Gọi __len__  -> 3
print(buf[-1])          # Gọi __getitem__ -> 45.0

```

---

## 5. `@dataclass` (Chuẩn Viết Lớp Dữ liệu Hiện đại — Python 3.7+) & Nguyên lý `Composition`

### 5.1. `@dataclass`: Giảm 80% Code Lặp lại (`Boilerplate Code`)

Khi tạo các lớp chủ yếu dùng để chứa dữ liệu cấu hình hoặc gói tin cảm biến, decorator `@dataclass` tự động sinh ra sẵn toàn bộ `__init__`, `__repr__`, và `__eq__` sạch đẹp:

```python
from dataclasses import dataclass, field

@dataclass(frozen=False) # Đặt frozen=True nếu muốn biến đối tượng thành Bất biến (Immutable & Hashable)!
class TelemetryPacket:
    sensor_id: str
    temperature: float
    voltage: float = 3.3
    # Dùng field(default_factory=list) để tránh bẫy Mutable Default Argument!
    tags: list[str] = field(default_factory=list)

    def is_critical(self) -> bool:
        return self.temperature > 85.0 or self.voltage < 2.8

pkt = TelemetryPacket(sensor_id="ESP32_01", temperature=88.5)
print(pkt)              # Tự động in đẹp: TelemetryPacket(sensor_id='ESP32_01', temperature=88.5, voltage=3.3, tags=[])
print(pkt.is_critical()) # True

```

### 5.2. Nguyên lý Thiết kế Vàng: `Composition over Inheritance` (Ưu tiên Kết hợp hơn Kế thừa)

* **Kế thừa (`Inheritance` — quan hệ "IS-A"):** Chỉ dùng khi lớp con thực sự là một phiên bản chuyên biệt của lớp cha (ví dụ: `TemperatureSensor` **IS-A** `BaseSensor`). Tránh kế thừa sâu quá 2–3 tầng.
* **Kết hợp (`Composition` — quan hệ "HAS-A"):** Xây dựng một hệ thống lớn bằng cách **lắp ghép nhiều đối tượng nhỏ độc lập vào bên trong nó**.
* Ví dụ: Một trạm biên `EdgeGateway` **CÓ (`HAS-A`)** một đối tượng `SerialReader` để đọc cổng COM, một đối tượng `NoiseFilter` để lọc nhiễu, và một đối tượng `MqttPublisher` để đẩy dữ liệu lên Cloud. Khi muốn đổi từ lọc trung bình sang lọc Kalman, bạn chỉ cần thay đúng linh kiện `NoiseFilter` mà không phải đập đi viết lại cây kế thừa.



---

**CHÚC MỪNG BẠN ĐÃ HOÀN THÀNH 100% BỘ TÀI LIỆU LÝ THUYẾT CHẶNG 1 (10/10 PHẦN)!**

### Thao tác khóa sổ kho tài liệu ngay bây giờ:

1. Mở file `01_theory_notes/part10_object_oriented_programming.md`, dán toàn bộ nội dung trên vào và bấm **Ctrl + S**.
2. Đẩy phần cuối cùng lên GitHub bằng Terminal:
```bash
git add . && git commit -m "docs: complete part 10 OOP, dunder methods, property, ABC and dataclass" && git push

```
