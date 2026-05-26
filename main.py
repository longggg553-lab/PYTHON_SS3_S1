print("HỆ THỐNG CHẤM CÔNG NHÂN VIÊN")

while True:

    # NHẬP SỐ LƯỢNG NHÂN VIÊN
    so_luong = int(input("\nNhập số lượng nhân viên: "))

    # VÒNG LẶP NHẬP NHÂN VIÊN
    for i in range(so_luong):

        print(f"\nNhân viên thứ {i + 1}")

        # NHẬP THÔNG TIN
        ten = input("Nhập tên nhân viên: ")
        so_ngay_lam = int(input("Nhập số ngày đi làm: "))

        # HIỂN THỊ THÔNG TIN
        print("\nThông tin vừa nhập:")
        print(f"Tên nhân viên : {ten}")
        print(f"Số ngày đi làm: {so_ngay_lam}")

        # ĐÁNH GIÁ CHUYÊN CẦN
        if so_ngay_lam < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")

        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    # HỎI TIẾP TỤC HAY KHÔNG
    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ")

    # DÙNG BREAK ĐỂ KẾT THÚC
    if tiep_tuc == "n":
        print("\nKết thúc chương trình.")
        break