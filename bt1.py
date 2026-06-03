delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# insert đầu -> mấy phần tử phía sau bị đẩy sang phải
# lúc này list sẽ là:
# ["GE000", "GE001", "GE002", "GE003-CANCEL", "GE004"]

delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")

# ban đầu tưởng GE002 ở index 1, nhưng sau khi insert thì nó bị dời sang index 2
# nên nếu dùng [1] là sửa nhầm GE001
delivery_orders[2] = "GE002-UPDATED"

# remove không xóa theo vị trí, mà xóa theo giá trị
# nên truyền 3 vào là sai (list không có số 3)
# phải xóa đúng chuỗi
delivery_orders.remove("GE003-CANCEL")

# pop() lấy phần tử cuối ra, đồng thời xóa luôn
# phải gán vào biến, không là mất luôn không in được
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)