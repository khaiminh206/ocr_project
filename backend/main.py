import warnings
# Tắt cảnh báo đỏ cho sạch mắt
warnings.filterwarnings("ignore")

from fastapi import FastAPI, UploadFile, File
from backend.database import insert_expense, get_all_expenses, init_db
from backend.ai_service import extract_invoice_with_gemini # Import hàm xịn vừa test
from PIL import Image
import io
from backend.database import insert_expense, get_all_expenses, init_db, clear_all_expenses
from contextlib import asynccontextmanager

# Định nghĩa vòng đời (Lifespan)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Phần chạy khi Server BẮT ĐẦU
    init_db()
    print("🚀 Server đã khởi động (Mode: Lifespan)!")
    yield
    # Phần chạy khi Server TẮT (nếu cần)
    print("🛑 Server đã tắt!")

# Gắn lifespan vào app ngay lúc tạo
app = FastAPI(lifespan=lifespan)

# 2. API Lấy lịch sử
@app.get("/expenses")
def get_history():
    return get_all_expenses()

# 3. API Quét hóa đơn (Dùng Gemini)
@app.post("/extract-invoice")
async def extract_invoice(file: UploadFile = File(...)):
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))
        
        print("⚡️ Đang gửi ảnh sang Gemini (Chế độ Multi-Scan)...")
        invoices_list = extract_invoice_with_gemini(image) # Nhận về 1 danh sách
        
        print(f"✅ Gemini tìm thấy {len(invoices_list)} hóa đơn!")
        
        saved_results = []
        
        # --- VÒNG LẶP: DUYỆT QUA TỪNG HÓA ĐƠN ĐỂ LƯU ---
        for invoice in invoices_list:
            vendor = invoice.get("vendor", "Không rõ")
            summary = invoice.get("summary", "")
            
            # Lưu từng cái vào Database
            insert_expense(
                date=invoice.get("date"),
                amount=invoice.get("total_amount"),
                content=f"[{vendor}] {summary}"
            )
            
            # Thêm vào danh sách kết quả để trả về Frontend
            saved_results.append({
                "vendor": vendor,
                "total": invoice.get("total_amount")
            })
            
        # Trả về thông báo tổng hợp
        return {
            "message": f"Đã lưu thành công {len(invoices_list)} hóa đơn!",
            "details": saved_results,
            # Giữ lại format cũ cho Frontend đỡ bị lỗi hiển thị (lấy cái đầu tiên đại diện)
            "date": invoices_list[0].get("date") if invoices_list else None,
            "total_amount": sum(item.get("total_amount", 0) for item in invoices_list),
            "raw_text": f"Đã quét {len(invoices_list)} hóa đơn: " + ", ".join([i.get("vendor", "") for i in invoices_list])
        }

    except Exception as e:
        print(f"❌ Lỗi Server: {str(e)}")
        return {"error": str(e)}
# API Xoá sạch dữ liệu (Thêm đoạn này vào cuối file)
@app.delete("/expenses")
def clear_history():
    clear_all_expenses()
    print("🧹 Đã dọn dẹp sạch sẽ Database!")
    return {"message": "Đã xoá toàn bộ dữ liệu"}