i = 1; total = 0; count_big_bill = 0; count_bill = 0
while True:
    cus_bill = int(input(f"Khách hàng {i} - Nhập vào giá trị hóa đơn:"))
    count_bill = i;
    total = total + cus_bill;
    if (cus_bill >= 1000000):
        count_big_bill += 1; 
    continue_chose = input("Có muốn nhập tiếp không? (C/K):");
    if (continue_chose.lower() == "k"):
        print("Thoát!");
        break;
    i = i + 1;

print("--Báo cáo tổng doanh thu cuối ngày Rikkei Store--")
print("Tổng hóa đơn đã xử lý:", count_bill);
print("Tổng doanh thu ngày hôm nay:", total);
print("Tổng hóa đơn lớn hơn 1 triệu:", count_big_bill);
print(f"Tỉ lệ hóa đơn lớn đạt {(count_big_bill / count_bill)*100}")