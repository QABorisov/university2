from typing import Optional
from pydantic import BaseModel


class DeleteGradeRequest(BaseModel):
    grade_id: Optional[int] = None
