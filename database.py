import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

url = os.getenv("DATABASE_URL", "sqlite:///user.db")

if url.startswith("postgres://"):
    url = url.replace("postgres://", "postgresql://", 1)

engine = create_engine(url, pool_pre_ping=True)

Base = declarative_base()
Session = sessionmaker(bind=engine)

class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

def init_db():
    Base.metadata.create_all(engine)

    with Session() as session:
        if session.query(User).count() == 0:
            names = [
                "Nguyễn Văn A",
                "Trần Thị B",
                "Lê Văn C",
                "Phạm Thị D",
                "Hoàng Văn E"
            ]

            session.add_all([User(name=name) for name in names])
            session.commit()

if __name__ == "__main__":
    init_db()
