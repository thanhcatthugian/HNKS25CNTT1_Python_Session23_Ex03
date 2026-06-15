from func_package import display_list,add_flight,calc_eta_time,create_folder
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
while True:
    try:
        decision = int(input("""===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
1. Hiển thị lịch trình và Thống kê hậu cần
2. Tiếp nhận chuyến bay mới
3. Tính thời gian hạ cánh dự kiến (ETA)
4. Khởi tạo thư mục lưu trữ log hệ thống
5. Thoát chương trình
==================================================
Nhập lựa chọn của bạn: """))
    except ValueError:
        print("Lựa chọn không hợp lệ, chỉ chọn 1 - 5")
    else:
        match decision:
            case 1:
                display_list.display_list(flights)
            case 2:
                add_flight.add_flight(flights)
            case 3:
                calc_eta_time.calc_eta_time(flights)
            case 4:
                create_folder.create_folder()
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, chỉ chọn 1 - 5")
'''
h giải quyết các bẫy dữ liệu được đưa ra 
Bẫy 1 — Trùng mã chuyến bay: Chặn ngay lập tức nếu người dùng nhập trùng mã RA001 hoặc RA002 ở chức năng thêm mới.
    sử dụng vòng lặp for để duyệt qua list, và dùng if-else để so sánh mã nhập vào với những mã đã có nếu tồn tại thì thông báo và yêu cầu người dùng nhập lại 
Bẫy 2 — Nhập sai định dạng ngày tháng: Ở chức năng 2, nếu người dùng nhập sai định dạng thời gian (ví dụ: 15/06/2026), khối try-except phải bắt được lỗi ValueError, đưa ra thông báo: "Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS".
    import thư viện datetime, sử dụng strptime để định dạng phần nhập thời gian, kết hợp với try-except, nếu rơi vào lỗi value error, thông báo và yêu cầu người dùng nhập laqij
Bẫy 3 — Trùng thư mục: Ở chức năng 4, nếu chạy lần thứ 2 (thư mục đã có sẵn), hệ thống phải in ra: "Thư mục đã tồn tại, bỏ qua bước khởi tạo" thay vì để văng lỗi FileExistsError.
    sử dụng os.path.exist để kiểm tra sự tồn tại để tránh lõi thư mục đã có sẵn hoặc có thể dùng os.makedirs để có thể tạo nhiều thư mục một lúc  
Bẫy 4 — Nhập lỗi Menu: Nhập chữ hoặc ký tự lạ tại Menu chính phải được bẫy lỗi bằng try-except ValueError, yêu cầu người dùng nhập lại từ 1-5.
    ép kiểu dũ liệu là int cho biến chọn menu
dùng try-except với lỗi value error để bắt lỗi chữ và bỏ trống, những trường hợp còn lại trường hợp case _ trong match -case sẽ giải quyết 
'''
    