

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c0e883f5898b44b19ea20aa3993b6dc7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAxNzkxMzYsInAiOnsicm9hIjp7Im5zIjpbIjI4ZDQyYzgzLWQ4NDAtNDZiMy05MjNkLTkxYTE2NjEwZGQyNiJdfSwicnciOnsibnMiOlsiMjhkNDJjODMtZDg0MC00NmIzLTkyM2QtOTFhMTY2MTBkZDI2Il19fSwicmlkIjoiMjg4N2UzZjctZGNlNS00NTMxLWExOGEtZjAzOGZmYmZmNDk5In0.-dwpPZjDqhHKQDE-3dfndTR95p7woDP0kY5jigg2-1vI-3fVxq-axSmSUTJ3H_EU1WQtFwUz9weRBk4gFkNSCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

