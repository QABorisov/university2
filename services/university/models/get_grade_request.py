from typing import Optional
from pydantic import BaseModel


class GetGradeRequest(BaseModel):
    teacher_id: Optional[int] = None
    student_id: Optional[int] = None
    group_id: Optional[int] = None
