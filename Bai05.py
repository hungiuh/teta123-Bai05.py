""" 
    Phân tích
        input: 
            + Nhập lựa chọn của người dùng
            + chức năng 3 : Nhập số duôi Serial
            + Ở đầu sẽ có đầu input cố định là raw_batch
        + output:
            + Chức năng 1:
                + Hiển thị mã vạch gốc 
            + Chức năng 2:
                + Format lại mã vạch và in ra báo cáo kiểm kê
            + Chức năng 3:
                + In ra bản tìm kiếm theo mã đuôi đó
            + Chức năng 4:
                + Thông báo và thoát chương trình
        Thiết kế giải pháp:
            + Ở phần menu ta sử dụng vòng while khi nào nhập 4 là sẽ thoát ra
            + EDGE CASE: NHẬP SAI LỰA CHỌN
            => THÔNG BÁO CHỨC NĂNG BẠN CHỌN SẼ KHÔNG TỒN TẠI VÀ NHẬP LẠI
            ta sẽ sử dụng các method như strip với len để tính toán và các method format khác nữa
        Thiết kế thuật toán
            + ở ngay ban đầu ta sẽ thông báo cho người dùng và menu và cho chọn
            + NẾU NGƯỜI DÙNG CHỌN SAI CHỨC NĂNG => BÁO LỖI VÀ QUAY TRỞ LẠI MENU CHỌN TIẾP
            + Chức năng 1: In ra đoạn mã gốc mà ta đã tạo trước đó
            + Chức năng 2: In ra bảng thống kê được định dạng lại chuỗi
                + NẾU 3 KÝ TỰ CUỐI LÀ CHỮ SỐ THÌ PASS CÒN LẠI SẼ LÀ REJECT không tính và số sản phẩm hợp lệ
            + Chức năng 3: Tìm kiếm với 2 mã số mà mình vừa nhập vào để so sánh
"""
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "
while True: 
    choose = int(input(
        "===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====\n"
        "1. Hiển thị chuỗi mã vạch gốc \n"
        "2. Giải mã, làm sạch và in báo cáo kiểm kê \n"
        "3. Tra cứu nhanh theo đuôi Serial \n"
        "4. Thoát chương trình \n"
        "Nhập lựa chọn của bạn (1-4): "
    ))
    
    match choose:
        case 1:
            print()
            print("=== DỮ LIỆU GỐC MÃ ===")
            print(raw_batch)
            print()
            
        case 2:
            print("=== BẢNG THỐNG KÊ SẢN PHẨM === \n")
            print(f"{"MÃ SP":<10} | {"XUẤT SỨ":<10} | {"NĂM XS":<10} | {"SERIAL":<10} | {"TRẠNG THÁI":<10}")
            print("="*60)
            valid_product = 0
            seperate = raw_batch.split(";")
            for vali in seperate:
                seperate_con = vali.strip().split("-")
                if(seperate_con[3].strip().isdigit()):
                    valid_product += 1
                print(
                    f"{seperate_con[0].strip():<10} | {seperate_con[1].strip():<10} | {"20" + seperate_con[2].strip():<10} | {seperate_con[3].strip():<10} | {"Reject" if (not seperate_con[3].strip().isdigit()) else "Pass":<10}"
                )
            print("="*60)
            print(f"Đã giải mã thành công {valid_product} / tổng số {len(seperate)} sản phẩm \n")
        
        case 3:
            input_serial = input("Vui lòng nhập 2 số cuối của serial: ").strip()
            seperate = raw_batch.split(";")
            print()
            print("=== THÔNG TIN SẢN PHẨM VỪA TÌM ===")
            print(f"{"MÃ SP":<10} | {"XUẤT SỨ":<10} | {"NĂM XS":<10} | {"SERIAL":<10} | {"TRẠNG THÁI":<10}")
            print("="*60)
            for vali in seperate:
                seperate_con = vali.strip().split("-")
                if(input_serial == seperate_con[3].strip()[-2:]):
                    print(
                    f"{seperate_con[0].strip():<10} | {seperate_con[1].strip():<10} | {"20" + seperate_con[2].strip():<10} | {seperate_con[3].strip():<10} | {"Reject" if (not seperate_con[3].strip().isdigit()) else "Pass":<10}"
                )
            print("="*60)
            print()
        case 4: 
            break
        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")