import easyocr
import numpy as np
from PIL import Image
import os

# Khởi tạo model
reader = easyocr.Reader(['vi', 'en'], gpu=False)

def extract_text_from_image(input_data):
    """
    Hàm này chấp nhận mọi loại đầu vào: Đường dẫn file, PIL Image, hoặc Bytes
    """
    try:
        image = input_data

        # TRƯỜNG HỢP 1: Nếu input là PIL Image (do main.py gửi sang) -> Chuyển thành Numpy Array
        if isinstance(input_data, Image.Image):
            image = np.array(input_data)
            
        # TRƯỜNG HỢP 2: Nếu input là file upload thô (có hàm read) -> Mở ảnh rồi chuyển thành Numpy
        elif hasattr(input_data, 'read'):
            img = Image.open(input_data)
            image = np.array(img)
            
        # TRƯỜNG HỢP 3: Nếu input là đường dẫn file (String) -> Giữ nguyên để EasyOCR tự đọc
        elif isinstance(input_data, str):
            pass # EasyOCR tự xử lý được string path
            
        # Bắt đầu đọc
        results = reader.readtext(image, detail=0)
        return " ".join(results)

    except Exception as e:
        return f"Lỗi OCR: {str(e)}"

# --- PHẦN TEST ---
if __name__ == "__main__":
    # Test thử với file ảnh có sẵn
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    test_path = os.path.join(parent_dir, "data", "test_bill.png")

    print(f"--- Đang đọc file: {test_path} ---")
    if os.path.exists(test_path):
        print(extract_text_from_image(test_path))
    else:
        print("Không tìm thấy ảnh test!")