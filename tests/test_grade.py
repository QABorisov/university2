import random

from faker import Faker

from test_university.logger.logger import Logger
from test_university.services.university.models.base_student import DegreeEnum
from test_university.services.university.models.base_teacher import SubjectEnum
from test_university.services.university.models.delete_grade_request import DeleteGradeRequest
from test_university.services.university.models.get_grade_request import GetGradeRequest
from test_university.services.university.models.get_stats_grade_request import GetStatsGradeRequest
from test_university.services.university.models.grade_request import GradeRequest
from test_university.services.university.models.group_request import GroupRequest
from test_university.services.university.models.put_grade_request import PutGradeRequest
from test_university.services.university.models.student_request import StudentRequest
from test_university.services.university.models.teacher_request import TeacherRequest
from test_university.services.university.university_service import UniversityService

faker = Faker()


class TestGrades:
    def test_grades_create(self, create_group_and_student_and_teacher):
        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade_response = university_service.create_grade(grade_request=grade)
        assert teacher_id == grade_response.teacher_id, (f"Wrong teacher_id. Actual: {grade_response.teacher_id},"
                                                         f"but expected: {teacher_id}")

        assert student_id == grade_response.student_id, (f"Wrong teacher_id. Actual: {grade_response.student_id},"
                                                         f"but expected: {student_id}")

    def test_get_grade(self, create_group_and_student_and_teacher):
        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade_response = university_service.create_grade(grade_request=grade)
        grade = grade_response.grade

        Logger.info("### Step 5. Get Grade")
        params = GetGradeRequest(
            group_id=group_id,
            student_id=student_id,
            teacher_id=teacher_id
        )
        grade_get_response = university_service.get_grade(get_grade_request=params)
        first_grade = grade_get_response[0]

        assert grade == first_grade.grade, (f"Wrong grade. Actual: {first_grade.grade},"
                                            f"but expected: {grade}")

    def test_delete_grade(self, create_group_and_student_and_teacher):
        text_response = "Grade deleted"

        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade_response = university_service.create_grade(grade_request=grade)
        grade_id = grade_response.id

        Logger.info("### Step 5. Delete Grade")

        grade_id_request = DeleteGradeRequest(
            grade_id=grade_id
        )
        grade_delete_response = university_service.delete_grade(delete_grade_request=grade_id_request)

        assert text_response in grade_delete_response.detail, (f"Wrong text. Actual: {grade_delete_response.detail},"
                                                               f"but expected: {text_response}")

    def test_put_grade(self, create_group_and_student_and_teacher):
        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade_create_response = university_service.create_grade(grade_request=grade)
        grade_id = grade_create_response.id

        Logger.info("### Step 5. Put Grade")
        possible_grades = [i for i in range(6) if i != grade_create_response.grade]
        grade_put_request = PutGradeRequest(
            grade_id=grade_id,
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.choice(possible_grades)
        )
        grade_put_response = university_service.put_grade(put_grade_request=grade_put_request)

        assert grade_create_response.grade != grade_put_response.grade, (
            f"Wrong grade. Actual: {grade_put_response.grade},"
            f"but expected: {grade_create_response.grade}")

    def test_get_stats_grade(self, create_group_and_student_and_teacher):
        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade1 = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade2 = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade3 = GradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            grade=random.randint(0, 5)

        )
        grade_create_response_1 = university_service.create_grade(grade_request=grade1)
        grade_create_response_2 = university_service.create_grade(grade_request=grade2)
        grade_create_response_3 = university_service.create_grade(grade_request=grade3)

        Logger.info("### Step 5. Get Stats Grade")
        params = GetStatsGradeRequest(
            teacher_id=teacher_id,
            student_id=student_id,
            group_id=group_id

        )
        get_stats_grade_response = university_service.get_stats_grade(get_stats_grade_request=params)
        assert get_stats_grade_response.count == 3, (f"Wrong grade. Actual: {get_stats_grade_response.count},"
                                                     f"but expected: {3}")
