import random

import requests.status_codes
from faker import Faker

from test_university.logger.logger import Logger
from test_university.services.university.helpers.grade_helper import GradeHelper
from test_university.services.university.helpers.group_helper import GroupHelper

faker = Faker()


class TestGradeContract:
    def test_get_stats_grade(self, create_group_and_student_and_teacher):
        # group_helpers = GroupHelper(api_utils=university_api_utils_anonym)
        # response = group_helpers.post_group({"name": faker.name()})
        # assert response.status_code == requests.status_codes.codes.unauthorized,\
        #     (f"from status code. Actual: {response.status_code}, "
        #      f"but expected: {requests.status_codes.codes.unauthorized}")

        data = create_group_and_student_and_teacher
        group_id = data["group_id"]
        student_id = data["student_id"]
        teacher_id = data["teacher_id"]
        university_service = data["university_service"]

        Logger.info("### Step 4. Greate Grade")
        grade_helper = GradeHelper(api_utils=university_service.api_utils)
        response_create_grade = grade_helper.post_grades(
            {"teacher_id": teacher_id, "student_id": student_id, "grade": random.randint(0, 5)})


        Logger.info("### Step 5. Get Stats Grade")
        response_get_stats_grade = grade_helper.get_stats_grades(
            params={"teacher_id": teacher_id, "student_id": student_id, "group_id": group_id})

        assert response_get_stats_grade.status_code == 200
