import datetime

# Dữ liệu ban đầu (Mock data)
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

# Cấu hình năm hiện tại (Năm hiện tại là 2026)
CURRENT_YEAR = 2026


# ==========================================
# HÀM BỔ TRỢ (HELPER FUNCTIONS)
# ==========================================

def parse_record(record_str):
    """Bóc tách chuỗi bệnh nhân thành các thành phần riêng biệt."""
    parts = record_str.split("-")
    return parts[0], parts[1], int(parts[2]), parts[3]


def find_patient_index(records, patient_id):
    """Tìm kiếm vị trí index của bệnh nhân dựa trên Mã BN. Trả về -1 nếu không thấy."""
    for index, record in enumerate(records):
        p_id, _, _, _ = parse_record(record)
        if p_id == patient_id:
            return index
    return -1


# ==========================================
# HÀM NGHIỆP VỤ CHÍNH (CORE FUNCTIONS)
# ==========================================

def display_records(records):
    """Chức năng 1: Xem danh sách hồ sơ bệnh án."""
    if not records:
        print("\nHệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for i, record in enumerate(records, 1):
        p_id, p_name, p_year, p_diag = parse_record(record)
        # Sử dụng f-string định dạng căn lề trái để tạo giao diện bảng ngay ngắn
        print(f"{i}. [{p_id}] {p_name.ljust(20)} | Năm sinh: {p_year} | Chẩn đoán: {p_diag}")
    print("--------------------------------------------------------------------------")


def add_patient(records):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới."""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    # 1. Nhập và chuẩn hóa Mã bệnh nhân
    p_id = input("Nhập mã bệnh nhân: ").strip().upper()
    
    # Kiểm tra trùng mã bệnh nhân (Bẫy dữ liệu 2)
    if find_patient_index(records, p_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    # 2. Nhập và chuẩn hóa Tên bệnh nhân
    p_name_input = input("Nhập tên bệnh nhân: ")
    # Thay thế dấu '-' thành khoảng trắng và viết hoa chữ cái đầu mỗi từ
    p_name = p_name_input.replace("-", " ").strip().title()

    # 3. Nhập và kiểm tra kiểm tra năm sinh (Bẫy dữ liệu 1)
    while True:
        p_year_input = input("Nhập năm sinh: ").strip()
        if p_year_input.isdigit():
            p_year = int(p_year_input)
            if 1900 <= p_year <= CURRENT_YEAR:
                break  # Năm sinh hợp lệ
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    # 4. Nhập và chuẩn hóa Chẩn đoán
    p_diag_input = input("Nhập chẩn đoán: ")
    # Thay thế dấu '-' thành khoảng trắng và viết hoa chữ cái đầu tiên của câu
    p_diag = p_diag_input.replace("-", " ").strip().capitalize()

    # Ghép chuỗi và lưu vào hệ thống
    new_record = f"{p_id}-{p_name}-{p_year}-{p_diag}"
    records.append(new_record)
    
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_record)


def update_diagnosis(records):
    """Chức năng 3: Cập nhật chẩn đoán theo Mã BN."""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    # Tìm vị trí bệnh nhân (Bẫy dữ liệu 3)
    index = find_patient_index(records, p_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {p_id}!")
        return

    # Lấy thông tin hiện tại
    _, p_name, p_year, old_diag = parse_record(records[index])
    print(f"\nTìm thấy bệnh nhân: {p_name}")
    print(f"Chẩn đoán hiện tại: {old_diag}")
    
    # Nhập chẩn đoán mới và chuẩn hóa chuỗi
    new_diag_input = input("Nhập chẩn đoán mới: ")
    new_diag = new_diag_input.replace("-", " ").strip().capitalize()

    # Cập nhật bằng cách tách chuỗi thành List, sửa và gộp lại
    record_parts = records[index].split("-")
    record_parts[3] = new_diag  # Thay thế chẩn đoán cũ ở vị trí cuối
    
    # Gán đè lại chuỗi mới vào danh sách gốc
    records[index] = "-".join(record_parts)
    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    """Chức năng 4: Báo cáo phân loại theo độ tuổi."""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    
    tre_em = 0
    truong_thanh = 0
    nguoi_cao_tuoi = 0

    for record in records:
        _, _, p_year, _ = parse_record(record)
        age = CURRENT_YEAR - p_year

        if age < 16:
            tre_em += 1
        elif 16 <= age <= 60:
            truong_thanh += 1
        else:
            nguoi_cao_tuoi += 1

    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {nguoi_cao_tuoi} bệnh nhân")
    print("--------------------------------------")


# ==========================================
# HÀM ĐIỀU KHIỂN CHÍNH (MAIN FUNCTION)
# ==========================================

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()