

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-652b5d7adcf84fdc9f2e366a8bf0ca62-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE5MTI1ODQsInAiOnsicm9hIjp7Im5zIjpbIjY3ZWEwMzkwLWU2NTYtNGUwNy04MDNlLTg1NTc4ZTcwZmJlMyJdfSwicnciOnsibnMiOlsiNjdlYTAzOTAtZTY1Ni00ZTA3LTgwM2UtODU1NzhlNzBmYmUzIl19fSwicmlkIjoiNjljYjkxMWYtZTBkOC00MWQxLTk2YTAtMzI3NjljZWYxYmZjIn0.JS9_s10iciXlJFyFSEJODZzMLcZ1Trp5t4cR6zRqsQJQF9OVdNBNWIZk89lkUGfM1SVvR1EKI21EsTIJqFMRBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

