from data import *
from utils import Utils
import allure

class TestLogin:
    @allure.title('Авторизация зарегистрированного пользователя')
    def test_login_already_registered_user(self, register_new_user_and_return_data):
        data, _ = register_new_user_and_return_data
        payload = {
            "email": data[0],
            "password": data[1]
        }
        response = Utils.send_login_user_request(payload)

        assert response.status_code == Codes.SUCCESS_CODE
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title('Авторизация без email')
    def test_login_without_email(self, register_new_user_and_return_data):
        data, _ = register_new_user_and_return_data
        payload = {
            "email": "",
            "password": data[1]
        }
        response = Utils.send_login_user_request(payload)

        assert response.status_code == Codes.UNAUTHORIZED_CODE
        assert response.json()["message"] == JsonResponses.INCORRECT_CREDENTIALS_RESPONSE

    @allure.title('Авторизация без пароля')
    def test_login_without_password(self, register_new_user_and_return_data):
        data, _ = register_new_user_and_return_data
        payload = {
            "email": data[0],
            "password": ""
        }
        response = Utils.send_login_user_request(payload)

        assert response.status_code == Codes.UNAUTHORIZED_CODE
        assert response.json()["message"] == JsonResponses.INCORRECT_CREDENTIALS_RESPONSE