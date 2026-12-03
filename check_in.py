
SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Vũ Đức Hải", 25],
    ["QT609", "Hoàng Thu Trang", 12],
]


def make_passengers():
    """Trả về bản sao danh sách hành khách."""
    return [passenger.copy() for passenger in SAMPLE_PASSENGERS]


def check_in(passengers, code, name, baggage):
    """Thêm hành khách và giữ danh sách tăng dần theo mã."""
    code = str(code).strip().upper()
    name = str(name).strip()

    # Kiểm tra định dạng mã: 2 chữ cái và 3 chữ số.
    if len(code) != 5 or not code[:2].isalpha() or not code[:2].isascii() or not code[2:].isdigit():
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.")

    if not name:
        raise ValueError("Họ tên không được để trống.")

    if any(passenger[0] == code for passenger in passengers):
        raise ValueError("Mã đặt chỗ đã tồn tại.")

    # Kiểm tra hành lý.
    if isinstance(baggage, bool):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40.")

    if isinstance(baggage, str):
        baggage = baggage.strip()
        if not baggage.isdigit():
            raise ValueError("Hành lý phải là số nguyên từ 0 đến 40.")
        baggage = int(baggage)
    elif not isinstance(baggage, int):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40.")

    if not 0 <= baggage <= 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40.")

    # Tìm vị trí chèn.
    position = 0
    while position < len(passengers) and passengers[position][0] < code:
        position += 1

    passengers.insert(position, [code, name, baggage])

    return position + 1, len(passengers)


def search_sequential(passengers, code):
    """Tìm kiếm tuần tự."""
    code = str(code).strip().upper()
    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

    return None, comparisons


def search_early_stop(passengers, code):
    """Tìm kiếm có dừng sớm."""
    code = str(code).strip().upper()
    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

        if passenger[0] > code:
            break

    return None, comparisons


def baggage_statistics(passengers):
    """Tính tổng hành lý và số người vượt 20 kg."""
    total = 0
    over_limit = 0

    for passenger in passengers:
        baggage = passenger[2]
        total += baggage

        if baggage > 20:
            over_limit += 1

    return total, over_limit
