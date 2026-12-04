from data import *
from utils import Utils
from generators import Generators
import allure


class TestRegistration:
    @allure.title('Создание уникального пользователя')
    def test_create_unique_user(self, register_new_user_and_return_data):
        data, response = register_new_user_and_return_data

        assert response.status_code == Codes.SUCCESS_CODE
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title('Создание уже зарегистрированного пользователя')
    def test_create_already_registered_user(self, register_new_user_and_return_data):
        data, response = register_new_user_and_return_data
        payload = {
            "email": data[0],
            "password": data[1],
            "name": data[2]
        }
        response = Utils.send_order_create_request(payload)

        assert response.status_code == Codes.FORBIDDEN_CODE
        assert response.json()["success"] is False
        assert response.json()["message"] == JsonResponses.USER_ALREADY_EXISTS_RESPONSE

    @allure.title('Создание пользователя без email')
    def test_create_user_without_email(self):
        payload = {
            "email": "",
            "password": Generators.generate_random_string_10_length(),
            "name": Generators.generate_random_string_10_length()
        }
        response = Utils.send_order_create_request(payload)

        assert response.status_code == Codes.FORBIDDEN_CODE
        assert response.json()["success"] is False
        assert response.json()["message"] == JsonResponses.REQUIRED_FIELDS_RESPONSE

    @allure.title('Создание пользователя без пароля')
    def test_create_user_without_password(self):
        payload = {
            "email": Generators.generate_random_email(),
            "password": "",
            "name": Generators.generate_random_string_10_length()
        }
        response = Utils.send_order_create_request(payload)

        assert response.status_code == Codes.FORBIDDEN_CODE
        assert response.json()["success"] is False
        assert response.json()["message"] == JsonResponses.REQUIRED_FIELDS_RESPONSE

    @allure.title('Создание пользователя без имени')
    def test_create_user_without_name(self):
        payload = {
            "email": Generators.generate_random_email(),
            "password": Generators.generate_random_string_10_length(),
            "name": ""
        }
        response = Utils.send_order_create_request(payload)

        assert response.status_code == Codes.FORBIDDEN_CODE
        assert response.json()["success"] is False
        assert response.json()["message"] == JsonResponses.REQUIRED_FIELDS_RESPONSE