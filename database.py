

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3237862dd09346b98fc3d16be66f0709-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg2NzQyNDEsInAiOnsicm9hIjp7Im5zIjpbImQ2ODFhOGNkLTE5ZDktNDliYS1hYjZjLWNiZWI0NGEwZDBkZCJdfSwicnciOnsibnMiOlsiZDY4MWE4Y2QtMTlkOS00OWJhLWFiNmMtY2JlYjQ0YTBkMGRkIl19fSwicmlkIjoiOTJhMGZiYzctNmQyMy00MzFkLThlMDItMWI2ZGE4ZWY1MzcyIn0.jmJuhERlZSIvr8GC3OzP_eyKGGU-KYsmI2nrG5zYptIiAkLoo65WAhnX2ZWpBejtQlxFXN-SUnyOfr0OJI3GAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

