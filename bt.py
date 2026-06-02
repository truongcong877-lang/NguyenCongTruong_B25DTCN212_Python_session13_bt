cars_parking = []
next_id = 1

while True:
    choice = input('''
=======================================
    QUẢN LÝ BÃI XE - SMART PARKING
=======================================
1. Check-in (Đăng ký xe vào)
2. Báo cáo tồn kho (Hiển thị danh sách)
3. Tìm kiếm xe (Theo biển số)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình
=======================================
Nhập lựa chọn của bạn (1-5): ''').strip()
    
    match choice:
        case '1':
            print('\n--- ĐĂNG KÝ XE VÀO ---')
            Plate = input('Nhập biển số xe: ').strip().upper()
            
            if not Plate:
                print('[ERR-01]: Biển số xe không được để trống!')
                continue

            found = False
            for car in cars_parking:
                if car['Plate'] == Plate:
                    found = True
                    break
            
            if found:
                print(f' Xe với biển số {Plate} đã tồn tại trong bãi!')
                continue

            while True:
                type_input = input('Chọn loại xe (1: Xe máy | 2: Ô tô): ').strip()
                if type_input == '1':
                    Type = 'Xe máy'
                    break
                elif type_input == '2':
                    Type = 'Ô tô'
                    break
                else:
                    print('Loại xe không hợp lệ! Vui lòng chọn 1 hoặc 2.')

            while True:
                entry_input = input('Nhập giờ vào bãi (0-23): ').strip()
                
                if not entry_input.isdigit():
                    print('Giờ vào phải là một số nguyên!')
                    continue
                
                Entry_time = int(entry_input)
                if 0 <= Entry_time <= 23:
                    break
                else:
                    print('Giờ vào phải nằm trong khoảng từ 0 đến 23!')

            new_car = {
                'id': next_id,
                'Plate': Plate,
                'Type': Type,
                'Entry_time': Entry_time
            }
            cars_parking.append(new_car)
            print(f' Thêm xe {Plate} vào bãi thành công! (ID: {next_id})')
            next_id += 1

        case '2':
            print('\n--- BÁO CÁO TỒN KHO ---')
            if not cars_parking:
                print('[ERR-04]: Hiện tại bãi xe trống (Không có dữ liệu).')
                continue
                
            print("-" * 65)
            print(f"| {'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<12} | {'Giờ vào':<10} |")
            print("-" * 65)
            for car in cars_parking:
                print(f"| {car['id']:<5} | {car['Plate']:<15} | {car['Type']:<12} | {car['Entry_time']:<10} |")
            print("-" * 65)

        case '3':
            print('\n--- TÌM KIẾM XE ---')
            search_plate = input('Nhập biển số xe cần tìm: ').strip().upper()
            if not search_plate:
                print('[ERR-01]: Biển số xe không được để trống!')
                continue

            found_car = None
            for car in cars_parking:
                if car['Plate'] == search_plate:
                    found_car = car
                    break
            
            if found_car:
                print('\n Kết quả tìm thấy:')
                print(f"ID: {found_car['id']}")
                print(f"Biển số: {found_car['Plate']}")
                print(f"Loại xe: {found_car['Type']}")
                print(f"Giờ vào: {found_car['Entry_time']}h")
            else:
                print(f'Không tìm thấy xe có biển số {search_plate} trong bãi.')

        case '4':
            print('\n--- CHECK-OUT & TÍNH PHÍ ---')
            checkout_plate = input('Nhập biển số xe ra bãi: ').strip().upper()
            if not checkout_plate:
                print('[ERR-01]: Biển số xe không được để trống!')
                continue

            car_index = None
            for i, car in enumerate(cars_parking):
                if car['Plate'] == checkout_plate:
                    car_index = i
                    break

            if car_index is None:
                print(f'Không tìm thấy xe có biển số {checkout_plate} để tính phí.')
                continue

            target_car = cars_parking[car_index]

            while True:
                exit_input = input(f'Nhập giờ ra bãi (Giờ vào là {target_car["Entry_time"]}h): ').strip()
                
                if not exit_input.isdigit():
                    print('Giờ ra phải là một số nguyên!')
                    continue
                
                exit_time = int(exit_input)
                if 0 <= exit_time <= 23:
                    if exit_time >= target_car['Entry_time']:
                        break
                    else:
                        print(f"Giờ ra ({exit_time}h) không được nhỏ hơn Giờ vào ({target_car['Entry_time']}h)!")
                else:
                    print("Giờ ra phải nằm trong khoảng từ 0 đến 23.")

            duration = exit_time - target_car['Entry_time']
            if duration == 0:
                duration = 1
                
            rate = 5000 if target_car['Type'] == 'Xe máy' else 20000
            total_fee = duration * rate

            print("\n Hoá đơn thanh toán:")
            print(f"Biển số: {target_car['Plate']} ({target_car['Type']})")
            print(f"Thời gian gửi: {duration} giờ")
            print(f"Tổng chi phí: {total_fee:,} VNĐ")

            cars_parking.pop(car_index)
            print(" Xe đã rời bãi thành công.")

        case '5':
            print('Đã thoát chương trình. Tạm biệt!')
            break

        case _:
            print('Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.')