

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-360c5caedd4a407aa2989c3220b15f0e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk2NzYzMTksInAiOnsicm9hIjp7Im5zIjpbIjRiYzRhYmIwLWUwMjgtNGVjMS04YzdjLTliN2E2ZGMwOTljZSJdfSwicnciOnsibnMiOlsiNGJjNGFiYjAtZTAyOC00ZWMxLThjN2MtOWI3YTZkYzA5OWNlIl19fSwicmlkIjoiMDk1NmVkNjYtZjEwMy00MDJjLTlmOGMtZjVkMWMyMmJmYWRiIn0._GDsg4TuxHAtc748FRkWo-ChOb9NtCBfXaH1SoMKnuLbPwRFaKPcXTsgsw7pNBS0vHwreHSRb4hcQ0nAbM-nDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

