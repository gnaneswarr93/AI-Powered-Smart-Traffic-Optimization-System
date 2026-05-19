from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String

DATABASE_URL = "sqlite:///./traffic.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

class TrafficRecord(Base):

    __tablename__ = "traffic_records"

    id = Column(Integer, primary_key=True, index=True)

    vehicle_count = Column(Integer)

    density = Column(String)

    green_time = Column(Integer)

Base.metadata.create_all(bind=engine)