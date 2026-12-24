from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

URL = "sqlite:///./todo.db"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    

engine = create_engine(URL,
                    connect_args={"check_same_thread" : False})



SessionLocal = sessionmaker(autoflush=False,bind=engine)

Base = declarative_base()
