import datetime
def add_flight(list):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    while True:
        found =False
        new_id = input("Nhập mã chuyến bay: ").strip().upper()
        if new_id == "":
            print("Không để trống mã chuyến bay")
        else:
            for i in list:
                if i["flight_id"] == new_id:
                    found = True
                    print("Mã chuyến bay đã tồn tại")
            if not found:
                break
    while True:
        try:
            new_amount = int(input("Nhập số lượng hành khách: "))
        except ValueError:
            print("Số hành khách cần là một số nguyên dương")
        else:
            if new_amount <= 0:
                print("Số hành khách cần là một số nguyên dương")
            else:
                break
    while True:
        try:
            new_depart = datetime.datetime.strptime(input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip(),"%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Thời gian cất cánh không hợp lệ")
        else:
            break
    while True:
        try:
            new_time = int(input("Nhập số phút bay: "))
        except ValueError:
            print("Thời gian bay cần là một số nguyên dương")
        else:
            if new_time <= 0:
                print("Thời gian bay cần là một số nguyên dương")
            else:
                break
    list.append({"flight_id": new_id, "passengers": new_amount, "depart_time": new_depart, "duration_min": new_time},)
    print(f">> Thêm chuyến bay {new_id} thành công!")
