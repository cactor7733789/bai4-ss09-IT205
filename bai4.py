order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(order_list)):
                    print(str(i + 1) + ". " + order_list[i])

        case "2":
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                sub_choice = input("Nhập lựa chọn của bạn: ")

                match sub_choice:
                    case "1":
                        order_code = input("Nhập mã đơn hàng: ")
                        status = input("Nhập trạng thái đơn hàng: ")

                        order_code = order_code.strip().upper()
                        status = status.strip().upper()

                        new_order = order_code + " - " + status
                        order_list.append(new_order)

                        print("Thêm đơn hàng thành công!")

                    case "2":
                        position_input = input("Nhập vị trí đơn hàng cần sửa: ")

                        if position_input.isdigit():
                            position = int(position_input)

                            if position >= 1 and position <= len(order_list):
                                order_code = input("Nhập mã đơn hàng mới: ")
                                status = input("Nhập trạng thái đơn hàng mới: ")

                                order_code = order_code.strip().upper()
                                status = status.strip().upper()

                                updated_order = order_code + " - " + status

                                index = position - 1
                                order_list[index] = updated_order

                                print("Cập nhật đơn hàng thành công!")
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ!")

                    case "3":
                        position_input = input("Nhập vị trí đơn hàng cần xóa: ")

                        if position_input.isdigit():
                            position = int(position_input)

                            if position >= 1 and position <= len(order_list):
                                index = position - 1
                                deleted_order = order_list.pop(index)

                                print("Đơn hàng vừa bị xóa:", deleted_order)
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ!")

                    case "4":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:
                parts = order.split(" - ")

                if len(parts) == 2:
                    status = parts[1]

                    match status:
                        case "PENDING":
                            pending_count += 1
                        case "DELIVERING":
                            delivering_count += 1
                        case "COMPLETED":
                            completed_count += 1
                        case "CANCELLED":
                            cancelled_count += 1

            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print("PENDING:", pending_count)
            print("DELIVERING:", delivering_count)
            print("COMPLETED:", completed_count)
            print("CANCELLED:", cancelled_count)
            print("Tổng số đơn hàng:", len(order_list))

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")