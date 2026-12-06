"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank."""

from doi_tien import (
    money,
    parse_amount,
    count_ways_v1,
    count_ways_v2,
    fewest_notes,
    benchmark,
)

# Ba số tiền dùng để đo hiệu năng.
AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    """Có sẵn. In menu chính."""

    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính của chương trình."""

    # Lưu số tiền của những lượt đổi thành công trong phiên.
    history = []

    # Lặp liên tục cho đến khi người dùng chọn thoát.
    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":

                text = input("Số tiền đổi (đồng): ")

                # Kiểm tra dữ liệu đầu vào.
                amount = parse_amount(text)

                # Gọi hàm tìm phương án ít tờ nhất.
                notes = fewest_notes(amount)

                # Tạo danh sách nội dung từng mệnh giá.
                parts = [
                    f"{count} tờ {money(denomination)}" for denomination, count in notes
                ]

                # In kết quả đổi tiền.
                print("Đổi: " + ", ".join(parts))

                # Chỉ lưu lịch sử khi đổi tiền hợp lệ.
                history.append((amount, notes))

            elif choice == "2":

                # Hiển thị menu phụ chọn thuật toán.
                print("1. Giải pháp 1  2. Giải pháp 2")

                solution = input("Chọn giải pháp: ").strip()

                # Kiểm tra lựa chọn menu phụ.
                if solution not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                # Nhập và kiểm tra số tiền.
                text = input("Số tiền đổi (đồng): ")
                amount = parse_amount(text)

                # Chọn hàm đếm số cách tương ứng.
                if solution == "1":
                    ways = count_ways_v1(amount)
                else:
                    ways = count_ways_v2(amount)

                # In tổng số cách đổi tiền.
                print(f"Có {ways} cách đổi {money(amount)}.")

            elif choice == "3":

                if not history:
                    print("Chưa có lượt đổi nào.")

                else:
                    print("===== LỊCH SỬ ĐỔI TIỀN =====")

                    # Hiển thị từng lượt đổi đã thực hiện.
                    for amount, notes in history:
                        print(f"Đã đổi: {money(amount)}")

            # Chức năng 4: Đo và so sánh hai giải pháp.
            elif choice == "4":

                rows = benchmark(AMOUNTS)

                print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")

                # In kết quả đo của từng số tiền.
                for amount, time_v1, time_v2 in rows:
                    print(f"{money(amount)} | " f"{time_v1:.2f} | " f"{time_v2:.2f}")

            elif choice == "5":
                print("Chúc mừng năm mới! Hẹn gặp lại.")
                break

            else:
                print("Lựa chọn không hợp lệ, " "vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")

        except EOFError:
            print("\nChúc mừng năm mới! Hẹn gặp lại.")
            break


if __name__ == "__main__":
    main()
