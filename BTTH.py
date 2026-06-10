import logging

logging.basicConfig(
    level=logging.INFO,
    filename='arena_tickets.log',
    format="%(asctime)s - [%(levelname)s] - %(message)s"
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]


def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("--- DANH SÁCH VÉ ---")
    print(
        f"{'Mã Vé':<8} | {'Tên Khách Hàng':<25} | {'Giá Vé':<10} | {'Chỗ Ngồi':<10} | {'Trạng Thái'}"
    )
    print("-" * 85)

    try:
        for item in tickets:
            item["ticket_id"]
            item["buyer_name"]
            item["price"]
            item["status"]
            item["seat"]

        for item in tickets:
            rank = "[ĐÃ HỦY]" if item["status"] == "Cancelled" else ""
            seat = f"{item['seat'][0]}-{item['seat'][1]}"

            print(
                f"{item['ticket_id']:<8} | "
                f"{item['buyer_name']:<25} | "
                f"{item['price']:<10} | "
                f"{seat:<10} | "
                f"{item['status']} {rank}"
            )

        logging.info("User viewed ticket list.")

    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        logging.error(f"Missing key while displaying ticket: {e}")

    print("-" * 85)


def book_ticket(tickets):
    print("--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ")

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return

    buyer_name = input("Nhập tên khách hàng: ")

    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    row = input("Nhập khu vực ghế: ").upper()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (row, seat_number)
    }

    tickets.append(new_ticket)

    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):
    print("--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input("Nhập mã vé cần đổi chỗ: ")

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:

            new_row = input("Nhập khu vực ghế mới: ").upper()

            while True:
                try:
                    new_seat = int(input("Nhập số ghế mới: "))
                    break
                except ValueError:
                    print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

            ticket["seat"] = (new_row, new_seat)

            print(
                f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_row}-{new_seat}."
            )

            logging.info(
                f"Seat changed for ticket {ticket_id} to {new_row}-{new_seat}"
            )
            return

    print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Change seat failed - Ticket {ticket_id} not found")


def cancel_ticket(tickets):
    print("--- HỦY VÉ ---")

    ticket_id = input("Nhập mã vé cần hủy: ")

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:

            if ticket["status"] == "Cancelled":
                print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
                return

            ticket["status"] = "Cancelled"

            print(f"\nThành công: Vé {ticket_id} đã được hủy.")
            logging.warning(f"Ticket {ticket_id} has been cancelled.")
            return

    print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")


def calculate_total_revenue(ticket_list):
    revenue = 0.0

    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            revenue += ticket["price"]

    return revenue


def calculate_revenue(tickets):
    print("--- BÁO CÁO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0

    try:
        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked_count += 1
            elif ticket["status"] == "Cancelled":
                cancelled_count += 1

        revenue = calculate_total_revenue(tickets)

        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {revenue}")

        logging.info(
            f"Revenue report generated. Total: {revenue}"
        )

    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(
            f"Missing key while calculating revenue: {e}"
        )


def main():
    option = ""

    while option != "6":
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("==========================================")

        option = input("Chọn chức năng (1-6): ")

        match option:
            case "1":
                print()
                display_tickets(ticket_db)

            case "2":
                print()
                book_ticket(ticket_db)

            case "3":
                print()
                change_seat(ticket_db)

            case "4":
                print()
                cancel_ticket(ticket_db)

            case "5":
                print()
                calculate_revenue(ticket_db)

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                logging.info("Ticket management system closed.")

            case _:
                print(
                    "Lựa chọn của bạn không hợp lệ, vui lòng nhập lựa chọn từ 1-6"
                )


if __name__ == "__main__":
    main()