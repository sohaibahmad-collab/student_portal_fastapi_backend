from sqlalchemy import Column, Integer, String, Float
from app.deps.database import Base

class StudentMarksEntry(Base):
    __tablename__ = "student_marks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    marks = Column(Float, nullable=False)
    subject = Column(String, nullable=False)
    grade = Column(String, nullable=False)
    date = Column(String, nullable=False)
    time = Column(String, nullable=False)
