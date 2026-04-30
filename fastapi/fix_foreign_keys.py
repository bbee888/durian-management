"""
修复数据库外键约束：为 packing_groups.batch_id 和 durians.group_id 添加级联删除
"""
import pymysql
from app.config import settings

# 解析数据库连接信息
# DATABASE_URL 格式: mysql+pymysql://user:password@host:port/dbname
url = settings.DATABASE_URL.replace("mysql+pymysql://", "")
user_pass, host_db = url.split("@")
user, password = user_pass.split(":")
host_port, database = host_db.split("/")
if ":" in host_port:
    host, port = host_port.split(":")
    port = int(port)
else:
    host = host_port
    port = 3306

conn = pymysql.connect(host=host, port=port, user=user, password=password, database=database)
cursor = conn.cursor()

try:
    # 1. 查找 packing_groups 表上 batch_id 的外键名
    cursor.execute("""
        SELECT CONSTRAINT_NAME 
        FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'packing_groups' 
        AND COLUMN_NAME = 'batch_id' AND REFERENCED_TABLE_NAME IS NOT NULL
    """, (database,))
    result = cursor.fetchone()
    
    if result:
        fk_name = result[0]
        print(f"找到 packing_groups.batch_id 外键: {fk_name}")
        # 删除旧外键，添加新的 CASCADE 外键
        cursor.execute(f"ALTER TABLE packing_groups DROP FOREIGN KEY `{fk_name}`")
        cursor.execute("""
            ALTER TABLE packing_groups 
            ADD CONSTRAINT `{fk_name}` 
            FOREIGN KEY (batch_id) REFERENCES sorting_batches(id) ON DELETE CASCADE
        """.format(fk_name=fk_name))
        print("packing_groups.batch_id 外键已更新为 ON DELETE CASCADE")
    else:
        print("packing_groups.batch_id 没有找到外键约束，尝试直接添加")
        try:
            cursor.execute("""
                ALTER TABLE packing_groups 
                ADD CONSTRAINT fk_packing_groups_batch_id 
                FOREIGN KEY (batch_id) REFERENCES sorting_batches(id) ON DELETE CASCADE
            """)
            print("packing_groups.batch_id CASCADE 外键已添加")
        except Exception as e:
            print(f"添加外键失败（可能已存在）: {e}")

    # 2. 查找 durians 表上 group_id 的外键名
    cursor.execute("""
        SELECT CONSTRAINT_NAME 
        FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'durians' 
        AND COLUMN_NAME = 'group_id' AND REFERENCED_TABLE_NAME IS NOT NULL
    """, (database,))
    result = cursor.fetchone()
    
    if result:
        fk_name = result[0]
        print(f"找到 durians.group_id 外键: {fk_name}")
        # 删除旧外键，添加新的 SET NULL 外键
        cursor.execute(f"ALTER TABLE durians DROP FOREIGN KEY `{fk_name}`")
        # 先修改列允许 NULL
        cursor.execute("ALTER TABLE durians MODIFY COLUMN group_id INT NULL")
        cursor.execute("""
            ALTER TABLE durians 
            ADD CONSTRAINT `{fk_name}` 
            FOREIGN KEY (group_id) REFERENCES packing_groups(id) ON DELETE SET NULL
        """.format(fk_name=fk_name))
        print("durians.group_id 外键已更新为 ON DELETE SET NULL")
    else:
        print("durians.group_id 没有找到外键约束，尝试直接添加")
        try:
            cursor.execute("ALTER TABLE durians MODIFY COLUMN group_id INT NULL")
            cursor.execute("""
                ALTER TABLE durians 
                ADD CONSTRAINT fk_durians_group_id 
                FOREIGN KEY (group_id) REFERENCES packing_groups(id) ON DELETE SET NULL
            """)
            print("durians.group_id SET NULL 外键已添加")
        except Exception as e:
            print(f"添加外键失败（可能已存在）: {e}")

    conn.commit()
    print("\n数据库外键约束修复完成！")

except Exception as e:
    conn.rollback()
    print(f"迁移失败: {e}")
    raise
finally:
    cursor.close()
    conn.close()
