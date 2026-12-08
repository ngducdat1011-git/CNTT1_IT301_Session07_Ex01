"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Mảng động chỉ đọc/gán
theo chỉ số; khi đầy thì tạo vùng mới có sức chứa gấp đôi.
"""


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        """Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Lấy phần tử tại chỉ số hợp lệ."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self):
        """Tạo vùng lưu trữ gấp đôi và chép các thuốc hiện có sang."""
        new_capacity = self._capacity * 2
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; nếu đầy thì gấp đôi vùng lưu trữ."""
        if self._size == self._capacity:
            self._resize()
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Tìm mã không phân biệt hoa thường; trả về chỉ số hoặc None."""
        target = str(code).strip().upper()
        self.checks = 0
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == target:
                return i
        return None

    def items(self):
        """Trả về danh sách thuốc, không lấy các ô trống."""
        result = []
        for i in range(self._size):
            result += [self._data[i]]
        return result


SAMPLE = [
    ["LC101", "Panadol Extra", 24],
    ["LC102", "Berberin", 15],
    ["LC103", "Vitamin C 500mg", 40],
]


def _normalize_code(code):
    """Chuẩn hóa và kiểm tra mã thuốc."""
    normalized = str(code).strip().upper()
    if len(normalized) != 5 or normalized[:2] != "LC" or not normalized[2:].isdigit():
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    return normalized


def _positive_quantity(qty_text):
    """Đổi số hộp thành số nguyên dương."""
    try:
        text = str(qty_text).strip()
        # Chỉ chấp nhận chuỗi biểu diễn số nguyên, không nhận số thập phân.
        if not text or not text.isdigit():
            raise ValueError
        quantity = int(text)
        if quantity <= 0:
            raise ValueError
        return quantity
    except (TypeError, ValueError):
        raise ValueError("Số hộp phải là số nguyên dương")


def make_shelf():
    """Tạo quầy có sẵn ba thuốc mẫu."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = 0
    shelf.checks = 0
    return shelf


def receive(shelf, code, name, qty_text):
    """Nhập thuốc; mã cũ thì cộng số hộp, mã mới thì thêm vào cuối.

    Lỗi (quầy giữ nguyên): mã sai dạng, số hộp không dương/không nguyên,
    hoặc tên thuốc mới để trống.
    """
    normalized_code = _normalize_code(code)
    quantity = _positive_quantity(qty_text)
    index = shelf.find(normalized_code)

    if index is not None:
        drug = shelf.get(index)
        drug[2] += quantity
        return "cộng", drug

    normalized_name = str(name).strip()
    if not normalized_name:
        raise ValueError("Tên thuốc không được để trống")

    drug = [normalized_code, normalized_name, quantity]
    shelf.append(drug)
    return "thêm", drug


def sell(shelf, code, qty_text):
    """Bán thuốc; không cho bán quá số lượng đang có."""
    normalized_code = _normalize_code(code)
    quantity = _positive_quantity(qty_text)
    index = shelf.find(normalized_code)
    if index is None:
        raise ValueError(f"Không có thuốc {normalized_code}")

    drug = shelf.get(index)
    if quantity > drug[2]:
        raise ValueError(f"Không đủ hàng: còn {drug[2]} hộp")
    drug[2] -= quantity
    return drug
