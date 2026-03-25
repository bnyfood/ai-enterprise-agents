import pyodbc

# ข้อมูลการเชื่อมต่อ
server = '192.168.1.252'
database = 'bnyfoodproducts'
username = 'svc_ai_acc'
# ใช้ f-string หรือ raw string พร้อมครอบ { } เพื่อป้องกันตัวอักษรพิเศษใน password
password = r"isylcsj'8;k,]y[" 

# บรรทัดนี้สำคัญมาก: ต้องเขียนให้ชิดขอบซ้ายสุด ห้ามมีช่องว่างนำหน้าเด็ดขาด
# และต้องครอบรหัสผ่านด้วย { } เพื่อให้ ODBC รับค่าที่มีตัวอักษรพิเศษได้ครบ
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={{{password}}};'

try:
    print(f"Connecting to {server} using {username}...")
    # บรรทัดนี้ก็ต้องชิดขอบในบล็อก try
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    
    # ทดสอบดึงชื่อ DB เพื่อยืนยันว่าสิทธิ์ db_owner ทำงานจริง
    cursor.execute("SELECT DB_NAME()")
    row = cursor.fetchone()
    print(f"✅ SUCCESS! Connected to: {row[0]}")
    
    conn.close()
except Exception as e:
    print(f"❌ Connection Fail: {e}")
