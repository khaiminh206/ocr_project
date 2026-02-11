import sqlite3
import os

# --- SỬA ĐOẠN NÀY: Dùng đường dẫn tuyệt đối ---
# Lấy đường dẫn của file database.py hiện tại
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Nối với tên file db -> Đảm bảo luôn tìm thấy expenses.db trong thư mục backend
DB_PATH = os.path.join(BASE_DIR, "expenses.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH) # Dùng đường dẫn tuyệt đối
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            amount INTEGER,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def insert_expense(date, amount, content):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO expenses (date, amount, content) VALUES (?, ?, ?)',
        (date, amount, content)
    )
    conn.commit()
    conn.close()
    # In ra để debug xem đã lưu chưa
    print(f"✅ Đã lưu vào DB tại {DB_PATH}: {amount} VNĐ")

def get_all_expenses():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses ORDER BY created_at DESC').fetchall()
    conn.close()
    return [dict(ix) for ix in expenses]

def clear_all_expenses():
    """Xoá sạch toàn bộ bảng expenses"""
    conn = get_db_connection()
    conn.execute('DELETE FROM expenses')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"Database đã được khởi tạo tại: {DB_PATH}")