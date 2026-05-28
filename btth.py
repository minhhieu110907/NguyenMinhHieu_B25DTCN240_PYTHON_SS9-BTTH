branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]


while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4):
"""))
    

    if choice == 1:
        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<12} | {'Trạng Thái'}")
        print("-" * 65)

        total_revenue = 0

        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"

            print(f"{branch_names[i]:<25} | {daily_revenues[i]:<12} | {status}")

            total_revenue += daily_revenues[i]

        print("-" * 65)
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_revenue} VND\n")
    elif choice == 2:
        max_price = max(daily_revenues)
        index_max_price = daily_revenues.index(max_price)

        min_price = min(daily_revenues)
        index_min_price = daily_revenues.index(min_price)

        print(f"""
        Cơ sở có doanh thu CAO NHẤT: {branch_names[index_max_price]} ({max_price} VND)
        Cơ sở có doanh thu THẤP NHẤT: {branch_names[index_min_price]} ({min_price} VND)
""")
    elif choice == 3:
        failed_branches = []
        print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
        for i, achieved in enumerate(target_achieved):
            if not achieved: 
                failed_branches.append(branch_names[i])

        print(failed_branches)
        
    elif choice == 4:
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
    elif choice not in [1,2,3,4]:
        print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")