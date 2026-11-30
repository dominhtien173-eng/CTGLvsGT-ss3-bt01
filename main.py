
from doanh_so import (
    make_staff,
    display_staff,
    rank_staff,
    add_sales,
    remove_staff,
    best_and_worst,
    count_kpi,
    average_sales
)


def show_employee(index, employee):
    print(
        f"{index}. {employee[0]} | {employee[1]} | "
        f"{employee[2]} triệu"
    )


def show_staff(staff):
    for index, employee in enumerate(staff, start=1):
        show_employee(index, employee)


def main():
    staff = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue

            print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
            sub_choice = input("Chọn cách xem: ").strip()

            if sub_choice == "1":
                show_staff(display_staff(staff))
            elif sub_choice == "2":
                show_staff(rank_staff(staff))
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
            sub_choice = input("Chọn thao tác: ").strip()

            if sub_choice == "1":
                staff_id = input("Mã nhân viên: ").strip()
                amount_input = input("Doanh số đơn mới (triệu): ").strip()

                try:
                    amount = int(amount_input)
                    add_sales(staff, staff_id, amount)
                except ValueError as error:
                    if str(error).startswith("invalid literal"):
                        print("Doanh số phải là số nguyên dương.")
                    else:
                        print(error)

            elif sub_choice == "2":
                staff_id = input("Mã nhân viên cần xóa: ").strip()

                try:
                    remove_staff(staff, staff_id)
                except ValueError as error:
                    print(error)

            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "3":
            best, worst = best_and_worst(staff)

            if best is None:
                print("Chưa có nhân viên nào.")
            else:
                print(
                    f"Cao nhất: {best[0]} | {best[1]} | "
                    f"{best[2]} triệu"
                )
                print(
                    f"Thấp nhất: {worst[0]} | {worst[1]} | "
                    f"{worst[2]} triệu"
                )

        elif choice == "4":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue

            print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
            sub_choice = input("Chọn thống kê: ").strip()

            if sub_choice == "1":
                threshold_input = input("Ngưỡng KPI (triệu): ").strip()

                try:
                    threshold = int(threshold_input)
                    result = count_kpi(staff, threshold)
                    print(
                        f"Đạt KPI {threshold} triệu: "
                        f"{result}/{len(staff)} nhân viên."
                    )
                except ValueError:
                    print("Ngưỡng KPI phải là số nguyên dương.")

            elif sub_choice == "2":
                average = average_sales(staff)
                print(
                    f"Doanh số trung bình: "
                    f"{average:.1f}".replace(".", ",") + " triệu"
                )

            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!.")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
