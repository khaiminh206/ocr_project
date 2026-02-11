# 💸 AI Personal Expense Tracker

Ứng dụng quản lý chi tiêu cá nhân tự động hóa bằng AI. Chỉ cần chụp ảnh hóa đơn, hệ thống sẽ tự động trích xuất thông tin, lưu trữ và vẽ biểu đồ báo cáo.

![Demo App](https://via.placeholder.com/800x400?text=Screenshot+App+Here) 
*(Bạn có thể thay link ảnh trên bằng ảnh chụp màn hình app của bạn)*

## 🚀 Tính năng nổi bật

- **OCR thông minh:** Sử dụng **Google Gemini 1.5 Flash** để đọc hóa đơn tiếng Việt/Anh cực chuẩn (kể cả hóa đơn viết tay hoặc mờ).
- **Auto Calculation:** Tự động tính tổng tiền nếu hóa đơn không ghi rõ (như phiếu order quán ăn).
- **Multi-scan:** Hỗ trợ quét và tách thông tin từ nhiều hóa đơn trong cùng một bức ảnh.
- **Dashboard trực quan:** Biểu đồ theo dõi chi tiêu theo ngày/tháng.
- **Lưu trữ an toàn:** Dữ liệu được lưu trong SQLite, dễ dàng backup và quản lý.

## 🛠 Công nghệ sử dụng

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **AI Model:** Google Gemini 1.5 Flash (via Google GenAI SDK)
- **Database:** SQLite
- **Image Processing:** PIL (Python Imaging Library)

## ⚙️ Cài đặt & Chạy thử

### 1. Clone dự án
```bash
git clone [https://github.com/username-cua-ban/ai-expense-tracker.git](https://github.com/username-cua-ban/ai-expense-tracker.git)
cd ai-expense-tracker