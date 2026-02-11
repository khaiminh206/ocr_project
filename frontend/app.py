import streamlit as st
import requests
from PIL import Image
import pandas as pd

# 1. Cấu hình trang Web
st.set_page_config(
    page_title="Sổ Thu Chi AI",
    page_icon="💸",
    layout="centered"
)
# ... (st.set_page_config ở trên) ...

# --- THANH BÊN (SIDEBAR) ---
with st.sidebar:
    st.header("⚙️ Cài đặt")
    if st.button("🗑️ Xoá sạch dữ liệu"):
        try:
            requests.delete("http://127.0.0.1:8000/expenses")
            st.toast("Đã xoá sạch lịch sử!", icon="✅")
            st.rerun() # Tự động load lại trang
        except Exception as e:
            st.error("Lỗi không xoá được.")

# ... (Phần st.title và code còn lại giữ nguyên) ...
st.title("💸 Quản Lý Chi Tiêu Thông Minh")
st.caption("Upload hóa đơn - AI tự động nhập liệu")

# --- PHẦN 1: TẢI ẢNH & QUÉT ---
st.divider()
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Upload Hóa Đơn")
    uploaded_file = st.file_uploader("Chọn ảnh (JPG, PNG)...", type=["jpg", "png", "jpeg"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Ảnh hóa đơn', use_container_width=True)

with col2:
    st.subheader("2. Kết Quả AI")
    if uploaded_file is not None:
        if st.button("🚀 Quét & Lưu ngay", type="primary"):
            with st.spinner("AI đang đọc hóa đơn..."):
                try:
                    # Gửi file sang Backend
                    files = {"file": uploaded_file.getvalue()}
                    response = requests.post("http://127.0.0.1:8000/extract-invoice", files=files)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success("✅ Đã lưu thành công!")
                        
                        # Hiển thị nhanh kết quả vừa quét
                        st.metric("📅 Ngày", data.get("date"))
                        st.metric("💰 Số tiền", f"{data.get('total_amount'):,} VNĐ")
                        
                        # Hiện text gốc trong 1 cái hộp đóng mở cho gọn
                        with st.expander("🔍 Xem nội dung thô (OCR Text)"):
                            st.text(data.get("raw_text"))
                    else:
                        st.error(f"Lỗi Server: {response.status_code}")
                except Exception as e:
                    st.error(f"Không kết nối được Backend: {e}")
    else:
        st.info("👈 Hãy chọn ảnh bên trái trước.")

# --- PHẦN 2: DASHBOARD (LỊCH SỬ) ---
st.divider()
st.header("📊 Báo Cáo Chi Tiêu")

# Nút reload
if st.button("🔄 Cập nhật danh sách mới nhất"):
    st.rerun()

try:
    # Gọi API lấy lịch sử từ Database
    res = requests.get("http://127.0.0.1:8000/expenses")
    
    if res.status_code == 200:
        data = res.json()
        
        if len(data) > 0:
            df = pd.DataFrame(data)

            # 1. Hiển thị Metrics tổng quan
            total_spend = df['amount'].sum()
            count_bill = len(df)
            
            m1, m2, m3 = st.columns(3)
            m1.metric("Tổng hóa đơn", f"{count_bill} cái")
            m2.metric("Tổng chi tiêu", f"{total_spend:,} VNĐ")
            m3.metric("Lần quét cuối", df.iloc[0]['created_at'][:10]) # Lấy ngày tạo gần nhất

            # 2. Vẽ biểu đồ cột
            st.subheader("Biểu đồ theo thời gian")
            st.bar_chart(df, x="date", y="amount", color="#4CAF50") # Màu xanh lá cây

            # 3. Bảng chi tiết (Đã format đẹp)
            st.subheader("Chi tiết giao dịch")
            st.dataframe(
                df,
                column_config={
                    "id": st.column_config.NumberColumn("ID", width="small"),
                    "date": st.column_config.TextColumn("Ngày hóa đơn", width="medium"),
                    "amount": st.column_config.NumberColumn(
                        "Số tiền (VNĐ)",
                        format="%d",  # Hiển thị số nguyên
                        width="medium"
                    ),
                    "content": st.column_config.TextColumn(
                        "Nội dung thô (OCR)",
                        width="large",
                        help="Nội dung gốc AI đọc được từ ảnh"
                    ),
                    "created_at": "Thời gian quét"
                },
                column_order=("date", "amount", "content"), # Chỉ hiện 3 cột quan trọng nhất
                hide_index=True,
                use_container_width=True
            )
        else:
            st.warning("Chưa có dữ liệu. Hãy quét hóa đơn đầu tiên của bạn!")
            
except Exception as e:
    st.error(f"Lỗi kết nối Database: {e}. Hãy kiểm tra xem Server Backend đã bật chưa.")