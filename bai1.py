# # Danh sách đơn hàng ban đầu
# delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# # Thêm đơn hàng mới vào cuối danh sách
# delivery_orders.append("GE004")

# # Chèn đơn hàng hỏa tốc vào đầu danh sách
# delivery_orders.insert(0, "GE000")

# # Sửa mã đơn hàng GE002 thành GE002-UPDATED
# delivery_orders[1] = "GE002-UPDATED"

# # Xóa đơn hàng bị khách hủy
# delivery_orders.remove(3)

# # Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
# delivery_orders.pop()

# print("Danh sách đơn hàng còn lại:", delivery_orders)
# print("Đơn hàng được bàn giao:", transferred_order)

'''
- sau khi delivery_orders.insert(0, "GE000") làm cho list thêm 1 phần tử ở ngay đầu
- Sửa sai vị trí của đơn hàng "GE002". do khi insert vào vị trí đầu khiến cho index bị thay đổi đi dẫn tới làm sai
- Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index  2
- Phương thức remove() xóa phần tử theo giá trị 
- Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh delivery_orders.remove("GE003-CANCEL")
- Phương thức pop() có tác dụng xóa theo index
-  chương trình báo lỗi khi in biến transferred_order do chưa đc khởi tạo
- Muốn lưu lại đơn hàng vừa lấy ra bằng pop() : transferred_order = delivery_orders.pop(3)
'''

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
# delivery_orders.remove()

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)