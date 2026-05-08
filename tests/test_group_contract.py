import requests.status_codes
from faker import Faker

from test_university.services.university.helpers.group_helper import GroupHelper

faker = Faker()


class TestGroupContract:
    def test_create_group_anonym(self, university_api_utils_anonym):
        group_helpers = GroupHelper(api_utils=university_api_utils_anonym)
        response = group_helpers.post_group({"name": faker.name()})
        assert response.status_code == requests.status_codes.codes.unauthorized, \
            (f"from status code. Actual: {response.status_code}, "
             f"but expected: {requests.status_codes.codes.unauthorized}")
