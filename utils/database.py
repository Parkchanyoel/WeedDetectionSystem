import sqlite3
import datetime

def init_db():
    """初始化数据库表"""
    conn = sqlite3.connect('weed_records.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS detection_records
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  image_name TEXT,
                  weed_count INTEGER,
                  weed_density REAL,
                  timestamp TEXT)''')
    conn.commit()
    conn.close()

def insert_record(image_name, weed_count, weed_density):
    """插入一条检测记录"""
    conn = sqlite3.connect('weed_records.db')
    c = conn.cursor()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO detection_records (image_name, weed_count, weed_density, timestamp) VALUES (?, ?, ?, ?)",
              (image_name, weed_count, weed_density, timestamp))
    conn.commit()
    conn.close()

def get_recent_records(limit=10):
    """获取最近 limit 条记录"""
    conn = sqlite3.connect('weed_records.db')
    c = conn.cursor()
    c.execute("SELECT image_name, weed_count, weed_density, timestamp FROM detection_records ORDER BY id DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return rows