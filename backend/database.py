from datetime import datetime, timezone
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func

Base = declarative_base()

class Ping(Base):
    __tablename__ = "ping"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ip_address = Column(String, nullable=False)
    time_stamp = Column(DateTime(timezone=True), server_default=func.now())



engine = create_engine("sqlite:///ping.db", echo=True)  
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)
