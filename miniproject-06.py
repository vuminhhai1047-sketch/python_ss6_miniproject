

laptop = 0
phone = 0
tablet = 0

while True:
    print('1.Xem báo cáo tồn kho:')
    print('2.Nhập kho:')
    print('3.Xuất kho:')
    print('4.Cảnh báo hàng tồn kho thấp:')
    print('0.Thoát chương trình:')

    while True:
        choice = int(input('Chọn chương trình:'))
        if choice < 0 or choice > 4:
            print('Lỗi - Xin vui lòng nhập lại lựa chọn')
        else:
            break

    match choice:
        case 1:
            print("\n===== BÁO CÁO TỒN KHO =====")
            print(f"Laptop: {laptop}")
            print(f"Phone: {phone}")
            print(f"Tablet: {tablet}")

            print("\n===== BIỂU ĐỒ TỒN KHO =====")

            print(f"Laptop ({laptop}): ", end="")
            for i in range(laptop):
                print("*", end="")
            print()

            print(f"Phone ({phone}): ", end="")
            for i in range(phone):
                print("*", end="")
            print()

            print(f"Tablet ({tablet}): ", end="")
            for i in range(tablet):
                print("*", end="")
            print()
        case 2:
            while True:
                ask = int(input('Bạn muốn nhập hàng nào (1-Laptop , 2-Phone , 3-Tablet):'))
                if ask < 1 or ask > 3:
                    print('Lỗi cú pháp - Xin vui lòng nhập lại')
                else:
                    break
            match ask:
                case 1:
                    while True:
                        laptop_add = int(input('Nhập số lượng cần thêm:'))
                        if laptop_add < 0:
                            print('Lỗi - Xin vui lòng nhập lại')
                        else:
                            laptop += laptop_add
                            break
                case 2:
                    while True:
                        phone_add = int(input('Nhập số lượng cần thêm:'))
                        if phone_add < 0:
                            print('Lỗi - Xin vui lòng nhập lại')
                        else:
                            phone += phone_add
                            break
                case 3:
                    while True:
                        tablet_add = int(input('Nhập số lượng cần thêm:'))
                        if tablet_add < 0:
                            print('Lỗi - Xin vui lòng nhập lại')
                        else:
                            tablet += tablet_add
                            break
                case _:
                    print('Lỗi cú pháp')
        case 3:
            while True:
                ask2 = int(input('Bạn muốn xuất hàng nào (1-Laptop , 2-Phone , 3-Tablet):'))
                if ask2 < 1 or ask2 > 3:
                    print('Lỗi cú pháp - Xin vui lòng nhập lại')
                else:
                    break
            match ask2:
                case 1:
                    while True:
                        laptop_decrease = int(input('Bạn muốn xuất bao nhiêu hóa đơn:'))
                        if laptop_decrease > laptop:
                            print('Lỗi dữ liệu - Vì hàng tồn kho không đủ')
                        elif laptop_decrease < 0:
                            print('Lỗi - Không thể xuất đơn bé hơn 0')
                        else:
                            laptop -= laptop_decrease
                            break
                case 2:
                    while True:
                        phone_decrease = int(input('Bạn muốn xuất bao nhiêu hóa đơn:'))
                        if phone_decrease > phone:
                            print('Lỗi dữ liệu - Vì hàng tồn kho không đủ')
                        elif phone_decrease < 0:
                            print('Lỗi - Không thể xuất đơn bé hơn 0')
                        else:
                            phone -= phone_decrease
                            break
                case 3:
                    while True:
                        tablet_decrease = int(input('Bạn muốn xuất bao nhiêu hóa đơn:'))
                        if tablet_decrease > tablet:
                            print('Lỗi dữ liệu - Vì hàng tồn kho không đủ')
                        elif tablet_decrease < 0:
                            print('Lỗi - Không thể xuất đơn bé hơn 0')
                        else:
                            tablet -= tablet_decrease
                            break
                case _:
                    print('Lỗi cú pháp - Xin vui lòng nhập lại')
                    break
        case 4:
            print('=' * 50)
            if laptop < 10:
                print(f'[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {laptop} sản phẩm)')
            
            if phone < 10:
                print(f'[CẢNH BÁO] Mặt hàng phone sắp hết (Chỉ còn {phone} sản phẩm)')

            if tablet < 10:
                print(f'[CẢNH BÁO] Mặt hàng tablet sắp hết (Chỉ còn {tablet} sản phẩm)')

            if laptop >= 10 and phone >= 10 and tablet >= 10:
                print(f'Không có sản phẩm nào gần hết hàng')
            print('=' * 50)
        case 0:
            break
        case _:
            print('Lỗi cú pháp')
            break