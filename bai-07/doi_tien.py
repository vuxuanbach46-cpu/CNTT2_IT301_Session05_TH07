"""Nghiệp vụ quầy đổi tiền mới dịp Tết của Vietcombank chi nhánh Hoàn Kiếm.

Khách đổi một số tiền (bội của 10.000đ, tối đa 3.000.000đ) sang tiền mới các mệnh giá trong DENOMS.
"Một cách đổi" là một bộ số tờ của từng mệnh giá (không quan tâm thứ tự đưa tờ).
"""

from functools import lru_cache
import timeit

DENOMS = [500000, 200000, 100000, 50000, 20000, 10000]
MAX_AMOUNT = 3000000


def money(amount):
    """Có sẵn. 1500000 -> "1.500.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_amount(text):
    """Có sẵn. Số tiền là số nguyên, bội của 10.000, từ 10.000 đến MAX_AMOUNT; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or int(text) % 10000 or not 10000 <= int(text) <= MAX_AMOUNT:
        raise ValueError("Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ")
    return int(text)


def count_ways_v1(amount, i=0):
    """Giải pháp 1. Số cách đổi amount bằng các mệnh giá DENOMS[i:]. Đệ quy."""
    if amount == 0:
        return 1

    if amount < 0 or i >= len(DENOMS):
        return 0

    # Giữ nguyên i vì vẫn có thể lấy tiếp mệnh giá này.
    take_one = count_ways_v1(amount - DENOMS[i], i)

    # Lựa chọn 2: Bỏ qua mệnh giá hiện tại.
    # Chuyển sang mệnh giá tiếp theo.
    skip_denom = count_ways_v1(amount, i + 1)

    # Tổng số cách là tổng của hai lựa chọn.
    return take_one + skip_denom


@lru_cache(maxsize=None)
def count_ways_v2(amount, i=0):
    """Giải pháp 2: Đệ quy có ghi nhớ kết quả (Memoization)."""

    # Điều kiện dừng: Đổi hết số tiền thì có một cách.
    if amount == 0:
        return 1

    # Không thể đổi nếu số tiền âm hoặc hết mệnh giá.
    if amount < 0 or i >= len(DENOMS):
        return 0

    # Lựa chọn 1: Lấy thêm một tờ mệnh giá hiện tại.
    take_one = count_ways_v2(amount - DENOMS[i], i)

    # Lựa chọn 2: Bỏ qua mệnh giá hiện tại.
    skip_denom = count_ways_v2(amount, i + 1)

    # Lưu kết quả để những lần gọi sau không phải tính lại.
    return take_one + skip_denom


def fewest_notes(amount, i=0):
    """Phương án ít tờ nhất: list bộ (mệnh giá, số tờ) theo mệnh giá giảm dần, bỏ mệnh giá 0 tờ.
    Lấy nhiều nhất có thể tờ mệnh giá lớn rồi đổi phần còn lại. Đệ quy trên các mệnh giá, không vòng lặp.
    """
    # Điều kiện dừng: Không còn tiền hoặc đã xét hết mệnh giá.
    if amount <= 0 or i >= len(DENOMS):
        return []

    # Lấy tờ tiền lớn nhất có thể thỏa mãn giá hiện tại
    denomination = DENOMS[i]
    # Tính số tờ tiền có thể lấy
    note_count = amount // denomination

    # Tính số tiền còn lại sau khi lấy các tờ hiện tại
    remaining = amount % denomination

    # Nếu số tờ lớn hơn 0 thì thêm vào kết quả.
    # Nếu bằng 0 thì bỏ qua mệnh giá này.
    current = [(denomination, note_count)] if note_count > 0 else []

    # Tiếp tục đổi phần tiền còn lại bằng mệnh giá nhỏ hơn.
    return current + fewest_notes(remaining, i + 1)


def benchmark(amounts, number=1):

    results = []

    # Duyệt từng số tiền cần kiểm tra hiệu năng.
    for amount in amounts:

        # Xóa bộ nhớ đệm để đo giải pháp 2 từ trạng thái ban đầu.
        count_ways_v2.cache_clear()

        # Đo thời gian chạy giải pháp 1.
        time_v1 = timeit.timeit(lambda: count_ways_v1(amount), number=number)

        # Xóa cache trước khi đo giải pháp 2.
        count_ways_v2.cache_clear()

        # Đo thời gian chạy giải pháp 2.
        time_v2 = timeit.timeit(lambda: count_ways_v2(amount), number=number)

        # Chuyển giây thành mili giây.
        ms_v1 = max(time_v1 * 1000, 0.000001)
        ms_v2 = max(time_v2 * 1000, 0.000001)

        # Lưu kết quả đo.
        results.append((amount, ms_v1, ms_v2))

    return results
