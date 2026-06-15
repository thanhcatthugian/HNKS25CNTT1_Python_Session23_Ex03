import os
def create_folder():
    if os.path.exists("aviation_logs"):
        print("Đã tồn tại thư mục aviation_logs")
    else:
        os.mkdir("aviation_logs")
        print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...\n"
              "[SYSTEM] Tạo thư mục thành công!"
              )