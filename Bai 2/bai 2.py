#code đề bài
""" 
    from datetime import * # Gây ô nhiễm không gian tên (Name collision)
    import os
    import math

    # Danh sách tệp tin truyền về từ phòng hậu kỳ
    raw_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
        {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
        {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
    ]

    # Code xử lý dồn cục, đặt tên biến tối nghĩa
    for f in raw_files:
        # 1. Tính số khối ổ đĩa chiếm dụng (Làm tròn lên)
        # Dev cũ tính sai logic do không biết dùng hàm làm tròn chuẩn của math
        blocks = int(f["size_bytes"] / 4096) + 1 
        
        # 2. Phân loại và tạo thư mục lưu trữ
        # Sẽ sập nguồn với lỗi FileExistsError ở vòng lặp thứ 2 khi thư mục 'media_vault' đã tồn tại
        os.mkdir("media_vault")
        
        # 3. Ép kiểu thời gian để kiểm tra điều kiện dọn dẹp (Lỗi crash nằm ở đây)
        up_date = datetime.strptime(f["upload_at"], "%Y-%m-%d")
        print(f"File: {f['filename']} -> Chiếm {blocks} blocks. Ngày up: {up_date}")
"""
""" 
 Tác hại của from datetime import *: lệnh này import tất cả hàm, class, biến từ module datetime vào namespace toàn cục của file hiện tại, gây lỗi namespace pollution
 Nếu thực hiện lệnh import trên, sau khi khai báo time = 120, class time của thư viện datetime sẽ ghi đè lên biến số nguyên => gây lỗi TypeError
 Thư viện os cung cấp hàm os.makedirs(name, exist_ok=True) tối ưu hơn để tạo các thư mục lồng nhau mà không lo văng lỗi """

#code sửa
import os
from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date


def main():
    raw_media_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500,
            "duration_sec": 180, "upload_at": "2026-06-10"},
        {"filename": "movie_trailer.mp4", "size_bytes": 105000,
            "duration_sec": 145, "upload_at": "2026-06-31"},
        {"filename": "clip_short.mp4", "size_bytes": 8200,
            "duration_sec": 15, "upload_at": "2026-05-15"}
    ]

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)

    success_count = 0
    total_files = len(raw_media_files)
    base_vault = "media_vault"

    for media_item in raw_media_files:
        filename = media_item["filename"]
        size_bytes = media_item["size_bytes"]
        upload_at = media_item["upload_at"]

        print(f"[TỆP TIN: {filename}]")

        up_date = parse_and_inspect_date(upload_at)

        if up_date is None:
            print(
                f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
            print()
            continue

        allocated_blocks = calculate_disk_blocks(size_bytes)

        file_extension = os.path.splitext(filename)[1].lower()
        category = "audio" if file_extension in [
            '.mp3', '.wav', '.flac'] else "video"

        target_path = os.path.join(base_vault, category)
        safe_create_dir(target_path)

        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {allocated_blocks} Blocks")
        print(
            f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{category}')")
        print()

        success_count += 1

    print("========================================================")
    print(
        f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")


if __name__ == "__main__":
    main()
