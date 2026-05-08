import requests

from test_university.services.general.helpers.base_helper import BaseHelper


class GradeHelper(BaseHelper):
    ENDPOINT_PREFIX = "/grades/"
    ROOT_ENDPOINT = f"{ENDPOINT_PREFIX}"
    STATS_ENDPOINT = F"{ENDPOINT_PREFIX}stats"

    def post_grades(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.ROOT_ENDPOINT, data=data)
        return response

    def get_grades(self, **kwargs):
        response = self.api_utils.get(self.ROOT_ENDPOINT, **kwargs)
        return response

    def delete_grades(self, grade_id, **kwargs):
        endpoint = f"{self.ROOT_ENDPOINT}{grade_id}"
        response = self.api_utils.delete(endpoint, **kwargs)
        return response

    def put_grades(self, grade_id, data: dict, **kwargs):
        endpoint = f"{self.ROOT_ENDPOINT}{grade_id}"
        response = self.api_utils.put(endpoint, data=data, **kwargs)
        return response

    def get_stats_grades(self, **kwargs):
        response = self.api_utils.get(self.STATS_ENDPOINT, **kwargs)
        return response
