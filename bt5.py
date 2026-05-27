'''
Input:

Lựa chọn menu
Mã đơn hàng

Output:

Danh sách đơn hàng
Thông báo cập nhật trạng thái
Thông báo lỗi nếu thao tác không hợp lệ
'''
order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:

    print("""
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case 1: 
            if len(order_list) == 0:
                print("Danh sách đơn hàng không hợp lệ!")
            else:
                print("\n Danh sách đơn hàng hiện tại: ")
                
                for i in range (len(order_list)):
                    print(f"{i + 1} {order_list[i]}")
                    
        case 2:
            item_code = input("Nhập mã đơn hàng: ").strip().upper()
            
            flag = False
            
            for i in range (len(order_list)):
                new = order_list[i].split("-")
                
                item = new[0]
                status = new[1]
                
                if item == item_code:
                    flag = True
                    
                    if status == "PENDING":
                        order_list[i] = item + "- ASSIGNED"
                        print("Đã gán đơn cho tài xế! ")
                    else: 
                        print("Chỉ có thể gán tài xế cho đơn hàng chờ xử lý ")
            if flag == False:
                print("Không tìm thấy mã đơn hàng! ")
                
        case 3:
            
            item_code = input("Nhập mã đơn hàng: ").strip().upper()
            
            flag = False
            
            for i in range (len(order_list)):
                new = order_list[i].split("-")
                
                item = new[0] 
                status = new[1]
                
                if item == item_code:
                    flag = True
                    
                    if status == "ASSIGNED":
                        order_list[i] = item + " - DELIVERING"
                        print("Đơn hàng đang được giao! ")
                    elif status == "DELIVERING":
                        order_list[i] = item + " - COMPLETED"
                        print("Đơn hàng đã được giao thành công! ")
                    elif status == "PENDING":
                        print("Đơn hàng chưa được gán cho tài xế! ")
                    elif status == "COMPLETED":
                        print("Đơn hàng đã được giao thành công! ")
                    elif status == "CANCEL":
                        print("Đơn hàng đã bị hủy! ")
                    
            if flag == False:
                print("Không tìm thấy đơn hàng! ")
                
        case 4: 
            
            item_code = input("Nhập mã đơn hàng muốn hủy: ").strip().upper()
            
            flag = False
            
            for i in range (len(order_list)):
                new = order_list[i].split("-")
                
                item = new[0] 
                status = new[1]
                
                if item == item_code:
                    flag = True
                    
                    if status == "PENDING" or status == "ASSIGNED": 
                        order_list[i] = item + " - CANCELLED"
                        print("Đơn hàng được hủy thành công! ")
                    elif status == "DELIVERING":
                        print("Đơn hàng đang giao, không thể hủy! ")
                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể hủy! ")
                    elif status == "CANCELED":
                        print("Đơn hàng đã hủy trước đó! ")
                        
            if flag == False:
                print("Không tìm thấy đơn hàng! ")
                
        case 5:

            print("Thoát chương trình.")
            break

        case _:

            print("Lựa chọn không hợp lệ!")

                    