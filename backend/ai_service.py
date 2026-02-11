import google.generativeai as genai
from PIL import Image
import json
import re
import os 
from dotenv import load_dotenv
# ⚠️ THAY MÃ CỦA BẠN VÀO ĐÂY (Giữ nguyên dấu ngoặc kép)
load_dotenv()

# Cấu hình
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("❌ Chưa tìm thấy API Key! Hãy kiểm tra file .env")

genai.configure(api_key=API_KEY)
# Dùng model Flash cho nhanh và rẻ (miễn phí)
model = genai.GenerativeModel('gemini-2.5-flash')

def extract_invoice_with_gemini(image_input):
    print("🤖 Đang gửi ảnh sang Google Gemini...")
    
    # --- SỬA PROMPT ĐỂ HỖ TRỢ NHIỀU HÓA ĐƠN ---
    prompt = """
    Bạn là một AI kế toán. Nhiệm vụ: Tìm và trích xuất thông tin của TẤT CẢ các hóa đơn có trong ảnh.
    
    Yêu cầu trả về kết quả là một DANH SÁCH JSON (JSON Array), mỗi phần tử là một hóa đơn:
    [
        {
            "date": "dd/mm/yyyy",
            "total_amount": 0,
            "vendor": "Tên cửa hàng A",
            "summary": "Tóm tắt món A"
        },
        {
            "date": "dd/mm/yyyy",
            "total_amount": 0,
            "vendor": "Tên cửa hàng B",
            "summary": "Tóm tắt món B"
        }
    ]
    
    Lưu ý:
    - Nếu trong ảnh có 2 tờ hóa đơn riêng biệt, hãy trả về mảng có 2 phần tử.
    - "total_amount" là số nguyên.
    """
    
    try:
        response = model.generate_content([prompt, image_input])
        clean_text = re.sub(r"```json|```", "", response.text).strip()
        data = json.loads(clean_text)
        
        # Đảm bảo kết quả luôn là một List (Danh sách)
        if isinstance(data, dict):
            return [data] # Nếu AI lỡ trả về 1 cái thì nhét nó vào list
        return data # Nếu là list rồi thì trả về luôn

    except Exception as e:
        print(f"❌ Lỗi Gemini: {e}")
        return [] # Trả về list rỗng nếu lỗi
# --- TEST THỬ NGAY TẠI ĐÂY ---
if __name__ == "__main__":
    # Đảm bảo bạn có file ảnh test_bill.png trong thư mục data để test
    try:
        import os
        # Tìm đường dẫn ảnh test
        current_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(os.path.dirname(current_dir), "data", "/Users/macos/Desktop/ocr_project/data/07e1db50-eab2-11e7-8e06-57b082aab18e.png")
        
        if os.path.exists(img_path):
            print("⏳ Đang gửi sang Google Gemini xử lý...")
            img = Image.open(img_path)
            result = extract_invoice_with_gemini(img)
            print("\nKết quả Gemini trả về:")
            print(json.dumps(result, indent=4, ensure_ascii=False))
        else:
            print("Không tìm thấy ảnh test để thử nghiệm.")
    except Exception as e:
        print(f"Lỗi test: {e}")