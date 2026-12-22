"""Bo kiem thu tu dong cho Bai 4: He thong thu tu len may bay Vietjet Air."""

import subprocess
import sys
from len_may_bay import (
    board_passengers,
    boarding_key,
    check_in_passenger,
    format_boarding_order,
    insertion_sort_passengers,
    make_passengers,
)


def test_1_sorting_and_immutability():
    """Muc 1: Kiem tra sap xep 3 tieu chi va khong sua danh sach goc."""
    passengers = make_passengers()
    snapshot = [p[:] for p in passengers]

    ordered = insertion_sort_passengers(passengers)
    assert passengers == snapshot, "Danh sach goc bi thay doi!"
    assert [p[0] for p in ordered] == [
        "VJ1004",
        "VJ1002",
        "VJ1006",
        "VJ1005",
        "VJ1003",
        "VJ1001",
    ], f"Sai thu tu: {ordered}"

    output = format_boarding_order(passengers)
    assert "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B" in output
    assert "4. VJ1005 | Thường | ghế 31A" in output
    assert "5. VJ1003 | Thường | ghế 31F" in output
    assert boarding_key(["VJ1005", "Thường", "31A"]) < boarding_key(
        ["VJ1003", "Thường", "31F"]
    )
    print("[DAT] Muc 1: Insertion sort 3 tieu chi & khong sua danh sach goc")


def test_2_check_in_and_edge_cases():
    """Muc 2: Kiem tra check-in chuan hoa va bat loi."""
    passengers = make_passengers()
    ticket = check_in_passenger(passengers, "vj1007", "thường", "25d")
    assert ticket == "VJ1007"
    assert passengers[-1] == ["VJ1007", "Thường", "25D"]

    cases = [
        ("AB1234", "Thường", "10A", "Mã vé phải có dạng VJ và 4 chữ số"),
        ("VJ1007", "Thường", "10A", "Hành khách đã check-in: VJ1007"),
        ("VJ1009", "VIP", "3A", "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"),
        ("VJ1010", "Thường", "45A", "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"),
        ("VJ1008", "Thường", "31f", "Ghế 31F đã có người"),
    ]
    for raw_t, raw_g, raw_s, expected_msg in cases:
        try:
            check_in_passenger(passengers, raw_t, raw_g, raw_s)
            raise AssertionError(f"Khong nem loi cho {(raw_t, raw_g, raw_s)}")
        except ValueError as exc:
            assert str(exc) == expected_msg, f"Nhan duoc '{exc}', mong doi '{expected_msg}'"
    print("[DAT] Muc 2: Check-in, chuan hoa va thong bao loi")


def test_3_board_passengers():
    """Muc 3: Kiem tra moi k khach va danh sach rong."""
    passengers = make_passengers()
    invited = board_passengers(passengers, 2)
    assert invited == ["VJ1004", "VJ1002"]
    assert len(passengers) == 4

    try:
        board_passengers(passengers, 0)
        raise AssertionError("Khong nem loi khi k=0")
    except ValueError as exc:
        assert str(exc) == "Số khách phải từ 1 đến 4"

    board_passengers(passengers, 4)
    assert format_boarding_order(passengers) == "Không còn khách chờ"
    print("[DAT] Muc 3: Moi k khach & xu ly danh sach rong")


def test_4_cli_integration():
    """Muc 4: Chay thu main.py voi chuoi dau vao co ca du lieu sai."""
    inputs = "\n".join([
        "1",
        "2", "vj1007", "thường", "25d",
        "2", "VJ1008", "Thường", "31f",
        "2", "VJ1009", "VIP", "3A",
        "3", "2",
        "9",
        "4",
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        check=True,
        encoding="utf-8",
    )
    out = proc.stdout
    assert "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B" in out
    assert "Đã check-in VJ1007" in out
    assert "Lỗi: Ghế 31F đã có người" in out
    assert "Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường" in out
    assert "Mời lên máy bay: VJ1004, VJ1002" in out
    print("[DAT] Muc 4: Kiem thu tich hop CLI main.py")


if __name__ == "__main__":
    test_1_sorting_and_immutability()
    test_2_check_in_and_edge_cases()
    test_3_board_passengers()
    test_4_cli_integration()
    print("\n=> TAT CA 4 MUC DEU DAT!")
