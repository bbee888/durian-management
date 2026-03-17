from app.database import engine, Base, SessionLocal
from app.models import User, Subscription, SortingBatch, Durian, PackingGroup, HardwareDevice, OperationLog, Order, HardwareLog
from app.auth import get_password_hash
from datetime import datetime, timedelta

def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        existing_user = db.query(User).filter(User.contact_phone == "13800138000").first()
        if not existing_user:
            user = User(
                username="13800138000",
                password_hash=get_password_hash("123456"),
                company_name="测试榴莲批发商行",
                contact_name="张三",
                contact_phone="13800138000",
                company_address="广东省广州市XX市场",
                account_status=1
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            
            subscription = Subscription(
                user_id=user.id,
                plan_name="标准版",
                plan_code="standard",
                start_time=datetime.now(),
                end_time=datetime.now() + timedelta(days=365),
                max_batches_per_month=50,
                max_durians_per_batch=200,
                status=1
            )
            db.add(subscription)
            db.commit()
            
            print("数据库初始化成功！")
            print("测试账号：13800138000")
            print("测试密码：123456")
        else:
            print("数据库已初始化，跳过创建测试数据")
            
    except Exception as e:
        print(f"初始化失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
