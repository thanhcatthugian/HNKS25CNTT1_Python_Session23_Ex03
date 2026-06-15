import math
def display_list(list):
    count = 1
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i in list:
        print(f"{count}. Mã: {i["flight_id"]} | Khởi hành: {i["depart_time"]} | Số khách: {i["passengers"]:<5} | Dự phòng: {math.ceil(i["passengers"]/10)} thùng nước.")
        count+=1