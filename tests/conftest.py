import random

import pytest

from test_university.logger.logger import Logger
from test_university.services.auth.auth_service import AuthService
from test_university.services.auth.models.login_request import LoginRequest
from test_university.services.auth.models.register_request import RegisterRequest
from test_university.services.university.models.base_student import DegreeEnum
from test_university.services.university.models.base_teacher import SubjectEnum
from test_university.services.university.models.group_request import GroupRequest
from test_university.services.university.models.student_request import StudentRequest
from test_university.services.university.models.teacher_request import TeacherRequest
from test_university.services.university.university_service import UniversityService
from test_university.utils.api_utils import ApiUtils
from faker import Faker

faker = Faker()


@pytest.fixture(scope="function", autouse=False)
def auth_api_utils_anonym():
    api_utils = ApiUtils(url=AuthService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def university_api_utils_anonym():
    api_utils = ApiUtils(url=UniversityService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def access_token(auth_api_utils_anonym):
    auth_service = AuthService(auth_api_utils_anonym)
    username = faker.user_name()
    password = faker.password(length=30, special_chars=True, digits=True, upper_case=True, lower_case=True)
    auth_service.register_user(register_request=RegisterRequest(username=username,
                                                                password=password,
                                                                password_repeat=password,
                                                                email=faker.email()))
    login_response = auth_service.login_user(login_request=LoginRequest(username=username,
                                                                        password=password))
    return login_response.access_token


@pytest.fixture(scope="function", autouse=False)
def auth_api_utils_admin(access_token):
    api_utils = ApiUtils(url=AuthService.SERVICE_URL, headers={"Authorization": f"Bearer {access_token}"})
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def university_api_utils_admin(access_token):
    api_utils = ApiUtils(url=UniversityService.SERVICE_URL, headers={"Authorization": f"Bearer {access_token}"})
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def create_group_and_student_and_teacher(university_api_utils_admin):
    Logger.info("### Step 1. Greate group")
    university_service = UniversityService(api_utils=university_api_utils_admin)
    group = GroupRequest(name=faker.name())
    group_response = university_service.create_group(group_request=group)
    group_id = group_response.id
    Logger.info("### Step 2. Greate student")
    student = StudentRequest(first_name=faker.name(),
                             last_name=faker.last_name(),
                             email=faker.email(),
                             degree=random.choice([option for option in DegreeEnum]),
                             phone=faker.numerify("+7##########"),
                             group_id=group_response.id)
    student_response = university_service.create_student(student_request=student)
    student_id = student_response.id

    Logger.info("### Step 3. Greate Teacher")
    teacher = TeacherRequest(first_name=faker.name(),
                             last_name=faker.last_name(),
                             subject=random.choice([option for option in SubjectEnum]))
    teacher_response = university_service.create_teacher(teacher_request=teacher)
    teacher_id = teacher_response.id

    return {
        "group_id": group_id,
        "student_id": student_id,
        "teacher_id": teacher_id,
        "university_service": university_service
    }
