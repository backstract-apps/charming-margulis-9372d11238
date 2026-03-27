

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e96c818683ff431f9a7090d328184c87-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMwNDE4ODMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkMTg3LWY2MDEtN2ExOS04MDJmLTFlYWUzZjk0N2Q3OCJdfSwicnciOnsibnMiOlsiMDE5Y2QxODctZjYwMS03YTE5LTgwMmYtMWVhZTNmOTQ3ZDc4Il19fSwicmlkIjoiM2RiYTUwODYtNTMyZi00YzllLWJmYjEtZTM1YWU5ZDM4ZWE5In0.5I8BIZrtM72MEMAGVq_xBb7NC0Ze42zRR3Z14R3D1o-xRaQNSDi3aKfuQrDnL2ciJfeuovKuGcWzLJa23_eaCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

