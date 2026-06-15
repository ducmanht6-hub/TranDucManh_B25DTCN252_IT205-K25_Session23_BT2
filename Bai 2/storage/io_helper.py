import os


def safe_create_dir(path):
    """
    Khởi tạo thư mục một cách an toàn, tự động kiểm tra nếu thư mục tồn tại thì bỏ qua
    """
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except Exception as e:
        print(f"[ERROR] Không thể tạo thư mục {path}. Chi tiết: {e}")
        return False
