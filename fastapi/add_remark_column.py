import pymysql
from app.config import settings

# 直接从配置中提取数据库连接信息
# 格式: mysql+pymysql://user:password@host:port/dbname
db_url = settings.DATABASE_URL
# 分割URL获取连接信息
parts = db_url.split('://')[1].split('/')
user_pass_host_port = parts[0]
dbname = parts[1]

user_pass, host_port = user_pass_host_port.split('@')
user, password = user_pass.split(':')
host, port = host_port.split(':')
port = int(port)

print("连接到数据库: " + host + ":" + str(port) + "/" + dbname)

# 连接到数据库
conn = pymysql.connect(
    host=host,
    port=port,
    user=user,
    password=password,
    db=dbname,
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

try:
    with conn.cursor() as cursor:
        # 检查cost_expense表是否存在remark字段
        cursor.execute("SHOW COLUMNS FROM cost_expense LIKE 'remark'")
        result = cursor.fetchone()
        
        if not result:
            # 添加remark字段
            sql = "ALTER TABLE cost_expense ADD COLUMN remark VARCHAR(255) DEFAULT NULL"
            cursor.execute(sql)
            conn.commit()
            print("成功添加remark字段到cost_expense表")
        else:
            print("remark字段已经存在，跳过添加")
finally:
    conn.close()
