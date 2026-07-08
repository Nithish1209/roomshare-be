import os
import sys

# Add project root to sys.path
sys.path.append(r"d:\WorkSpace\roomshare-be")

try:
    from app.database import engine
    from sqlalchemy import text
    
    print("Attempting to connect to the database...")
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Connection successful! Result:", result.scalar())
except Exception as e:
    print("Connection failed!")
    print(e)