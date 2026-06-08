

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5d3d262ae567446a8447fe80642a97e8-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA5NDYwMDksInAiOnsicm9hIjp7Im5zIjpbIjAxOWVhOGE3LTc3MDEtN2JjMi05NmI5LTUxZTJjY2Y2YzY3YSJdfSwicnciOnsibnMiOlsiMDE5ZWE4YTctNzcwMS03YmMyLTk2YjktNTFlMmNjZjZjNjdhIl19fSwicmlkIjoiMzY3M2JiNTctMmYxOS00OWRlLTk5ZGEtZTM2YTkzNTFlNzM4In0.hfVIqS2cvwgsXoiPqTP-BQhWP6dnnfFZZPLX-HOVzDBWOAmBoSatyOrDRrMl1WSOg8sppvjnS3iwFz865VeaBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

