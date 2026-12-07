import allure
import pytest

from data import Messages
from helpers import generate_random_string, login_courier


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться, успешный запрос возвращает id')
    def test_login_courier_success_returns_id(self, courier_login_payload):
        response = login_courier(courier_login_payload)

        assert response.status_code == 200
        assert isinstance(response.json()['id'], int)

    @allure.title('Нельзя авторизоваться без обязательного поля {missing_field}')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_without_required_field_returns_error(self, courier_login_payload, missing_field):
        del courier_login_payload[missing_field]

        response = login_courier(courier_login_payload)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.LOGIN_NOT_ENOUGH_DATA

    @allure.title('Нельзя авторизоваться с неправильным полем {wrong_field}')
    @pytest.mark.parametrize('wrong_field', ['login', 'password'])
    def test_login_with_wrong_credentials_returns_error(self, courier_login_payload, wrong_field):
        courier_login_payload[wrong_field] = generate_random_string()

        response = login_courier(courier_login_payload)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCOUNT_NOT_FOUND

    @allure.title('Нельзя авторизоваться под несуществующим пользователем')
    def test_login_nonexistent_courier_returns_error(self):
        payload = {'login': generate_random_string(), 'password': generate_random_string()}

        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCOUNT_NOT_FOUND
