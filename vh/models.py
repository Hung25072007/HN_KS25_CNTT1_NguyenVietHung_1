from sqlalchemy import Integer, Column, String
from database import Base

class StudentModel(Base):
    __tablename__ = "students"
    id: int = Column(Integer,primary_key=True,autoincrement=True)
    full_name: str = Column(String(100))
    class_name: str = Column(String(150))
    email: str = Column(String(100))
    phone_number: str = Column(Integer)