from test_university.services.university.models.base_grade import BaseGrade
from typing import Optional


class PutGradeRequest(BaseGrade):
    grade_id: Optional[int] = None
