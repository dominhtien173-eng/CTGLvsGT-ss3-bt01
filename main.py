
from doanh_so import make_staff


def show_board(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ")

    if choice == "1":
        for i, person in enumerate(staff, 1):
            print(f"{i}. {person[0]} | {person[1]} | {person[2]} triệu")

    elif choice == "2":
        ranked = sorted(staff, key=lambda person: -person[2])

        for i, person in enumerate(ranked, 1):
            print(f"{i}. {person[0]} | {person[1]} | {person[2]} triệu")

    else:
        print("Lựa chọn không hợp lệ.")


def update_staff(staff):
    print("1. Cộng doanh số đơn mới")
    print("2. Xóa nhân viên nghỉ việc")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        staff_id = input("Nhập mã nhân viên: ")
        amount = input("Doanh số đơn mới (triệu): ")

        person = None
        for p in staff:
            if p[0] == staff_id:
                person = p
                break

        if person is None:
            print(f"Lỗi: Không có nhân viên {staff_id}")
            return

        try:
            amount = int(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Doanh số phải là số nguyên dương.")
            return

        person[2] += amount
        print(f"Đã cập nhật doanh số cho {staff_id}.")

    elif choice == "2":
        staff_id = input("Nhập mã nhân viên cần xóa: ")

        for i, person in enumerate(staff):
            if person[0] == staff_id:
                staff.pop(i)
                print(f"Đã xóa nhân viên {staff_id}.")
                return

        print(f"Lỗi: Không có nhân viên {staff_id}")

    else:
        print("Lựa chọn không hợp lệ.")


def find_extremes(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    highest = staff[0]
    lowest = staff[0]

    for person in staff[1:]:
        if person[2] > highest[2]:
            highest = person

        if person[2] < lowest[2]:
            lowest = person

    print(f"Cao nhất: {highest[0]} | {highest[1]} | {highest[2]} triệu")
    print(f"Thấp nhất: {lowest[0]} | {lowest[1]} | {lowest[2]} triệu")


def statistics(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ")

    if choice == "1":
        try:
            kpi = int(input("Ngưỡng KPI (triệu): "))
            if kpi <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Ngưỡng KPI phải là số nguyên dương.")
            return

        count = 0
        for person in staff:
            if person[2] >= kpi:
                count += 1

        print(f"Đạt KPI {kpi} triệu: {count}/{len(staff)} nhân viên.")

    elif choice == "2":
        average = sum(person[2] for person in staff) / len(staff)
        average_text = f"{average:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {average_text} triệu")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            show_board(staff)

        elif choice == "2":
            update_staff(staff)

        elif choice == "3":
            find_extremes(staff)

        elif choice == "4":
            statistics(staff)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

