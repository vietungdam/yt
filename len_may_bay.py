"""Module xu ly nghiep vu thu tu len may bay cua Vietjet Air."""

GROUP_PRIORITY = {
    "Hỗ trợ đặc biệt": 0,
    "SkyBoss": 1,
    "Thường": 2,
}

CANONICAL_GROUPS = {
    "hỗ trợ đặc biệt": "Hỗ trợ đặc biệt",
    "skyboss": "SkyBoss",
    "thường": "Thường",
}


def make_passengers():
    """Tra ve danh sach 6 hanh khach mau [ma_ve, nhom, ghe]."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def normalize_ticket(raw_ticket):
    """Chuan hoa va kiem tra ma ve (dạng VJ + 4 chu so)."""
    ticket = raw_ticket.strip().upper()
    if len(ticket) != 6 or not ticket.startswith("VJ") or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    return ticket


def normalize_group(raw_group):
    """Chuan hoa va kiem tra nhom hanh khach (khong phan biet hoa thuong)."""
    key = raw_group.strip().lower()
    if key not in CANONICAL_GROUPS:
        raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")
    return CANONICAL_GROUPS[key]


def parse_seat(raw_seat):
    """Chuan hoa va kiem tra ghe (hang 1-40 va chu A-F)."""
    seat = raw_seat.strip().upper()
    if len(seat) < 2 or len(seat) > 3:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_str = seat[:-1]
    col = seat[-1]
    if not row_str.isdigit() or col not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_str)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return f"{row}{col}", row, col


def boarding_key(passenger):
    """Tao khoa so sanh 3 tieu chi: nhom tang, hang giam (-row), chu ghe tang."""
    _, group, seat = passenger
    _, row, col = parse_seat(seat)
    return (GROUP_PRIORITY[group], -row, col)


def insertion_sort_passengers(passengers):
    """Sap xep ban sao danh sach hanh khach bang thuat toan Insertion sort."""
    sorted_list = [p[:] for p in passengers]
    for i in range(1, len(sorted_list)):
        current = sorted_list[i]
        current_key = boarding_key(current)
        j = i - 1
        while j >= 0 and boarding_key(sorted_list[j]) > current_key:
            sorted_list[j + 1] = sorted_list[j]
            j -= 1
        sorted_list[j + 1] = current
    return sorted_list


def format_boarding_order(passengers):
    """Tra ve chuoi hien thi thu tu len may bay (khong sua danh sach goc)."""
    if not passengers:
        return "Không còn khách chờ"
    ordered = insertion_sort_passengers(passengers)
    lines = []
    for idx, (ticket, group, seat) in enumerate(ordered, start=1):
        lines.append(f"{idx}. {ticket} | {group} | ghế {seat}")
    return "\n".join(lines)


def check_in_passenger(passengers, raw_ticket, raw_group, raw_seat):
    """Kiem tra hop le va them hanh khach moi vao danh sach cho."""
    ticket = normalize_ticket(raw_ticket)
    for existing_ticket, _, _ in passengers:
        if existing_ticket == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    group = normalize_group(raw_group)
    seat, _, _ = parse_seat(raw_seat)
    for _, _, existing_seat in passengers:
        if existing_seat == seat:
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, group, seat])
    return ticket


def board_passengers(passengers, k):
    """Moi k khach dau danh sach theo thu tu uu tien va xoa khoi danh sach cho."""
    n = len(passengers)
    if n == 0:
        raise ValueError("Số khách phải từ 1 đến 0")
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = insertion_sort_passengers(passengers)
    selected = ordered[:k]
    selected_tickets = {p[0] for p in selected}

    # Xoa cac khach da len may bay khoi danh sach goc
    remaining = [p for p in passengers if p[0] not in selected_tickets]
    passengers[:] = remaining

    return [p[0] for p in selected]
