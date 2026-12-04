from urls import Urls
from data import Codes, JsonResponses, OrderData
from generators import Generators
import requests
import allure

class TestCreateOrder:
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_authorization(self, register_new_user_and_return_data):
        data, response = register_new_user_and_return_data
        access_token = response.json()['accessToken']
        headers = {'Authorization': access_token}
        response = requests.post(
            Urls.ORDERS_URL,
            json=Generators.get_random_order(),
            headers=headers
            )

        assert response.status_code == Codes.SUCCESS_CODE
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_authorization(self):
        response = requests.post(
            Urls.ORDERS_URL,
            json=Generators.get_random_order()
            )

        assert response.status_code == Codes.SUCCESS_CODE
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients(self):
        response = requests.post(
            Urls.ORDERS_URL,
            json=Generators.get_random_order()
            )

        assert response.status_code == Codes.SUCCESS_CODE
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self):
        response = requests.post(
            Urls.ORDERS_URL,
            json=OrderData.ORDER_WITHOUT_INGREDIENTS
            )

        assert response.status_code == Codes.INSUFFICIENT_DATA_CODE
        assert response.json()['success'] is False
        assert response.json()['message'] == (JsonResponses.INGREDIENT_IDS_REQUIRED_RESPONSE)

    @allure.title('Создание заказа с неверным хешем ингредиентов') #запланированно провальный тест для обнаружения бага. Выдаёт 400 вместо 500
    def test_create_order_with_invalid_ingredient_hash(self):
        response = requests.post(
            Urls.ORDERS_URL,
            json=OrderData.ORDER_WITH_INVALID_HASH
            )
        assert response.status_code == Codes.INTERNAL_SERVER_ERROR_CODE
