from backend.db.database import SessionLocal
from backend.db.models import User
import logging

# Suppress sqlalchemy logs
logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)

db = SessionLocal()
try:
    users = db.query(User).all()
    print(f"Total users: {len(users)}")
    
    for user in users:
        print(f"\nUser: {user.email}")
        print(f"  Name: {user.name}")
        print(f"  Role: {user.role}")
        print(f"  Status: {user.status}")
        print(f"  Password hash length: {len(user.password_hash)} chars")
        print(f"  Password hash (first 50 chars): {user.password_hash[:50]}")
finally:
    db.close()
