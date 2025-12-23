from pydantic import BaseModel
from typing import Optional

class StudentMarksBase(BaseModel):
    name: str
    marks: float
    subject: str
    grade: str
    date: str
    time: str

class StudentMarksCreate(StudentMarksBase):
    pass

class StudentMarksUpdate(BaseModel):
    name: Optional[str] = None
    marks: Optional[float] = None
    subject: Optional[str] = None
    grade: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None

class StudentMarksOut(StudentMarksBase):
    id: int

    class Config:
        orm_mode = True
