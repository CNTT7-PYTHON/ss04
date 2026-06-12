# Yêu cầu người dùng nhập vào tổng số lượng hóa đơn đã xuất trong ca .
total_bill = int(input("Nhập tổng số lượng hóa đơn:")); # 5
max_bill = 0; min_bill = 0;
for i in range(1, total_bill + 1):
    bill_value = int(input(f"Nhập vào hóa đơn thứ {i}:"));
    if (i == 1):
        min_bill = bill_value;
    
    if (bill_value > max_bill):
        max_bill = bill_value

    if (bill_value < min_bill):
        min_bill = bill_value;

print("Hóa đơn có giá trị lớn nhất là:", max_bill)
print("Hóa đơn có giá trị lớn nhất là:", min_bill)
