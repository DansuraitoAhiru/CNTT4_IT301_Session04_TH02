"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    number = input(prompt).strip()  

    try:
        value = int(number)  # Chuyển chuỗi thành số nguyên
    except ValueError:
        raise ValueError(message)  # Không chuyển được thì báo lỗi

    if value < low or value > high:  # Kiểm tra giới hạn
        raise ValueError(message)
    return value  # Trả về số nguyên hợp lệ


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None  # Tiền gửi ban đầu
    rate_bp = None   # Lãi suất theo điểm cơ bản

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                try:
                    money_text = input("Tiền gửi (đồng): ").strip()
                    rate_text = input("Lãi suất (%/năm): ").strip()
                    principal = parse_money(money_text)
                    rate_bp = parse_rate(rate_text)
                    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "2":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                    result = balance_after(principal, rate_bp, months)
                    print(f"Sau {months} tháng: {money(result)}")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "3":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    target_text = input("Số tiền mục tiêu (đồng): ")
                    target = parse_money(target_text)
                    months = months_to_reach(principal, rate_bp, target)
                    print(f"Cần {months} tháng để đạt {money(target)}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "4":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    years = read_count("Số năm: ", 1, 50, "Số năm phải từ 1 đến 50")
                    results = yearly_table(principal, rate_bp, years)
                    for i, balance in enumerate(results, start=1):
                        print(f"Năm {i}: {money(balance)}")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

            case _:
                print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()