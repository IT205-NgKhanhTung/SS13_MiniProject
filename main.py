vehicles_db = [
    {
        "id": "V001",
        "plate": "29A-12345",
        "type": "car",
        "entry_time": 8
    },
    {
        "id": "V002",
        "plate": "30B-99999",
        "type": "motorbike",
        "entry_time": 10
    }
]

id_counter = 3

while True:
    print("\n" + "="*45)
    print("        QUAN LY BAI XE - SMART PARKING")
    print("="*45)
    print(" 1. Check-in (Đăng ký xe vào)")
    print(" 2. Báo cáo của bãi (Hiển thị danh sách)")
    print(" 3. Tìm kiếm xe (Theo biển số)")
    print(" 4. Check-out (Xe lấy ra ra & Tính phí)")
    print(" 5. Thoát chương trình")
    print("="*45)
    
    luachon = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if luachon == "1":
        print("\n--- CHECK-IN (ĐĂNG KÝ XE VÀO) ---")
        plate = input("Nhập biển số xe: ").strip().upper()
        if not plate:
            print("[Lỗi] Biển số không được để trống!")
            continue
            
        trung_xe = False
        for v in vehicles_db:
            if v["plate"] == plate:
                trung_xe = True
                break
        if trung_xe:
            print("[Lỗi] Xe này hiện đã có trong bãi!")
            continue
            
        v_type = input("Nhập loại xe (car/motorbike): ").strip().lower()
        if v_type not in ["car", "motorbike"]:
            print("[Lỗi] Loại xe không hợp lệ!")
            continue
            
        try:
            entry_time = int(input("Nhập giờ vào bãi (0-23): "))
            if entry_time < 0 or entry_time > 23:
                print("[Lỗi] Giờ vào không hợp lệ!")
                continue
        except ValueError:
            print("[Lỗi] Định dạng giờ không hợp lệ!")
            continue
            
        new_id = f"V{id_counter:03d}"
        id_counter += 1
        
        new_vehicle = {
            "id": new_id,
            "plate": plate,
            "type": v_type,
            "entry_time": entry_time
        }
        vehicles_db.append(new_vehicle)
        print(f"Đã check-in thành công xe {plate} vào bãi với ID {new_id}!")

    elif luachon == "2":
        if not vehicles_db:
            print("[Thông báo] Bãi xe hiện đang trống!")
        else:
            print(f"{'STT':<4} | {'BIỂN SỐ XE':<12} | {'LOẠI XE':<10} | {'GIỜ VÀO':<8}")
            print("-" * 45)
            for idx, v in enumerate(vehicles_db, start=1):
                print(f"{idx:<4} | {v['plate']:<12} | {v['type']:<10} | {v['entry_time']:<2} giờ")
            print("-" * 45)

    elif luachon == "3":
        plate = input("Nhập biển số xe cần tìm: ").strip().upper()
        
        target_v = None
        for v in vehicles_db:
            if v["plate"] == plate:
                target_v = v
                break
                
        if target_v:
            print(f"Thông tin xe tìm thấy: {target_v}")
        else:
            print(f"[Lỗi] Không tìm thấy biển số {plate} trong hệ thống!")

    elif luachon == "4":
        plate = input("Nhập biển số xe cần ra: ").strip().upper()
        
        target_v = None
        for v in vehicles_db:
            if v["plate"] == plate:
                target_v = v
                break
                
        if not target_v:
            print(f"[Lỗi] Không tìm thấy biển số {plate} trong hệ thống!")
            continue
            
        try:
            exit_time = int(input("Nhập giờ ra: "))
            if exit_time < 0 or exit_time > 23:
                print("[Lỗi] Giờ ra không hợp lệ!")
                continue
        except ValueError:
            print("[Lỗi] Định dạng giờ không hợp lệ!")
            continue
            
        if exit_time <= target_v["entry_time"]:
            print("[Lỗi] Giờ ra phải sau hoặc bằng giờ vào!")
            continue
            
        duration = exit_time - target_v["entry_time"]
        rate = 10000 if target_v["type"] == "car" else 3000
        total_fee = duration * rate
        
        print(f"Tổng phí phải trả: {total_fee:,} VND")
        vehicles_db.remove(target_v)
        print(f"[Thành công] Xe có biển số {plate} đã xuất bãi.")

    elif luachon == "5":
        print("\nĐã thoát hệ thống Smart Parking!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5!")
