import pytest
from utils import Utils
from generators import Generators

@pytest.fixture
def register_new_user_and_return_data():
    email = Generators.generate_random_string_10_length() + "@yandex.ru"
    password = Generators.generate_random_string_10_length()
    first_name = Generators.generate_random_string_10_length()
    payload = {
        "email": email,
        "password": password,
        "name": first_name
    }
    response = Utils.send_registration_user_request(payload)

    yield [email, password, first_name], response

