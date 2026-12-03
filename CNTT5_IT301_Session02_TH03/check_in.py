"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    code = text.strip().upper()
    # Kiểm tra độ dài: 2 chữ cái + 3 chữ số = 5 ký tự
    if len(code) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    # Kiểm tra 2 ký tự đầu là chữ cái
    if not code[:2].isalpha():
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    # Kiểm tra 3 ký tự cuối là chữ số
    if not code[2:].isdigit():
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    text = text.strip()
    if not text.isdigit():
        raise ValueError("Số hành khách phải là số nguyên dương")
    num = int(text)
    if num <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return num


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k >= len(passengers):
        return passengers[:]
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k >= len(passengers):
        return passengers[:]
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    target = code.strip().upper()
    steps = 0
    for p in passengers:
        steps += 1
        if p[0] == target:
            return p, steps
    return None, steps


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    target = code.strip().upper()
    steps = 0
    for p in passengers:
        steps += 1
        if p[0] == target:
            return p, steps
        if p[0] > target:
            # Đã gặp mã lớn hơn target, dừng sớm vì danh sách đã sắp xếp tăng dần
            return None, steps
    return None, steps


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    # Chuẩn hóa và kiểm tra mã
    code = normalize_code(code_text)
    
    # Kiểm tra mã đã check-in
    for p in passengers:
        if p[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
    
    # Kiểm tra họ tên
    name_clean = name.strip()
    if not name_clean:
        raise ValueError("Họ tên không được để trống")
    
    # Kiểm tra hành lý
    kg_text = kg_text.strip()
    if not kg_text.isdigit():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    kg = int(kg_text)
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    
    # Tìm vị trí chèn (index 0-based)
    pos = 0
    for i, p in enumerate(passengers):
        if p[0] > code:
            pos = i
            break
    else:
        # Nếu không break thì chèn ở cuối
        pos = len(passengers)
    
    # Chèn hành khách mới
    new_passenger = [code, name_clean, kg]
    passengers.insert(pos, new_passenger)
    
    # Trả về vị trí 1-based
    return pos + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    over_limit = 0
    for p in passengers:
        total_kg += p[2]
        if p[2] > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit
