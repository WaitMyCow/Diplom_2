import requests
import allure
from urls import Urls

class Utils:
    @staticmethod
    @allure.step('Отправка запроса на регистрацию пользователя')
    def send_registration_user_request(payload):
        return requests.post(
            Urls.REGISTER_URL,
            json=payload
        )

    @staticmethod
    @allure.step('Отправка запроса на логин пользователя')
    def send_login_user_request(payload):
        return requests.post(
            Urls.LOGIN_URL,
            json=payload
        )

    @staticmethod
    @allure.step('Отправка запроса на создание заказа')
    def send_order_create_request(payload):
        return requests.post(
            Urls.REGISTER_URL,
            json=payload
        )
