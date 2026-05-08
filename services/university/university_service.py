from test_university.services.general.base_service import BaseService
from test_university.services.university.helpers.grade_helper import GradeHelper
from test_university.services.university.helpers.group_helper import GroupHelper
from test_university.services.university.helpers.student_helper import StudentHelper
from test_university.services.university.helpers.teacher_helper import TeacherHelper
from test_university.services.university.models.delete_grade_request import DeleteGradeRequest
from test_university.services.university.models.delete_grade_response import DeleteGradeResponse
from test_university.services.university.models.get_grade_request import GetGradeRequest
from test_university.services.university.models.get_grade_response import GetGradeResponse
from test_university.services.university.models.get_stats_grade_request import GetStatsGradeRequest
from test_university.services.university.models.get_stats_grade_response import GetStatsGradeResponse
from test_university.services.university.models.grade_request import GradeRequest
from test_university.services.university.models.grade_response import GradeResponse
from test_university.services.university.models.group_request import GroupRequest
from test_university.services.university.models.group_response import GroupResponse
from test_university.services.university.models.put_grade_request import PutGradeRequest
from test_university.services.university.models.put_grade_response import PutGradeResponse
from test_university.services.university.models.student_request import StudentRequest
from test_university.services.university.models.student_response import StudentResponse
from test_university.services.university.models.teacher_request import TeacherRequest
from test_university.services.university.models.teacher_response import TeacherResponse
from test_university.utils.api_utils import ApiUtils


class UniversityService(BaseService):
    SERVICE_URL = "http://127.0.0.1:8001"

    def __init__(self, api_utils: ApiUtils):
        super().__init__(api_utils)

        self.group_helper = GroupHelper(self.api_utils)
        self.student_helper = StudentHelper(self.api_utils)
        self.teacher_helper = TeacherHelper(self.api_utils)
        self.grade_helper = GradeHelper(self.api_utils)

    def create_group(self, group_request: GroupRequest) -> GroupResponse:
        response = self.group_helper.post_group(json=group_request.model_dump())
        return GroupResponse(**response.json())

    def create_student(self, student_request: StudentRequest) -> StudentResponse:
        response = self.student_helper.post_student(json=student_request.model_dump())
        return StudentResponse(**response.json())

    def create_teacher(self, teacher_request: TeacherRequest) -> TeacherResponse:
        response = self.teacher_helper.post_teacher(json=teacher_request.model_dump())
        return TeacherResponse(**response.json())

    def create_grade(self, grade_request: GradeRequest) -> GradeResponse:
        response = self.grade_helper.post_grades(data=grade_request.model_dump())
        return GradeResponse(**response.json())

    def get_grade(self, get_grade_request: GetGradeRequest) -> list[GetGradeResponse]:
        response = self.grade_helper.get_grades(params=get_grade_request.model_dump())
        return [GradeResponse(**item) for item in response.json()]

    def delete_grade(self, delete_grade_request: DeleteGradeRequest) -> DeleteGradeResponse:
        response = self.grade_helper.delete_grades(grade_id=delete_grade_request.grade_id)
        return DeleteGradeResponse(**response.json())

    def put_grade(self, put_grade_request: PutGradeRequest) -> PutGradeResponse:
        response = self.grade_helper.put_grades(grade_id=put_grade_request.grade_id,
                                                data=put_grade_request.model_dump())
        return PutGradeResponse(**response.json())

    def get_stats_grade(self, get_stats_grade_request: GetStatsGradeRequest) -> GetStatsGradeResponse:
        response = self.grade_helper.get_stats_grades(params=get_stats_grade_request.model_dump())
        return GetStatsGradeResponse(**response.json())
