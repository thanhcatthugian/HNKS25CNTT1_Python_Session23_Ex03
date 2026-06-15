import datetime
def calc_eta_time(list):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    while True:
        found =False
        new_id = input("Nhập mã chuyến bay: ").strip().upper()
        if new_id == "":
            print("Không để trống mã chuyến bay")
        else:
            for i in list:
                expect  = datetime.datetime.strptime(i["depart_time"],"%Y-%m-%d %H:%M:%S") + datetime.timedelta(minutes=i["duration_min"])
                if i["flight_id"] == new_id:
                    found = True
                    print(f"-> Chuyến bay {new_id} cất cánh lúc: {i["depart_time"]}")
                    print(f"-> Thời gian hạ cánh dự kiến (ETA): {expect}")
            if not found:
                print("Mã chuyến bay không tồn tại")
            else:
                break
