import allure
import pytest

from data import Messages
from helpers import create_courier


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать со всеми обязательными полями')
    def test_create_courier_success(self, courier_payload):
        response = create_courier(courier_payload)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier_returns_conflict(self, registered_courier):
        response = create_courier(registered_courier)

        assert response.status_code == 409
        assert response.json()['message'] == Messages.LOGIN_ALREADY_USED

    @allure.title('Нельзя создать курьера с логином, который уже есть')
    def test_create_courier_with_existing_login_returns_conflict(
            self, registered_courier, courier_payload):
        courier_payload['login'] = registered_courier['login']

        response = create_courier(courier_payload)

        assert response.status_code == 409
        assert response.json()['message'] == Messages.LOGIN_ALREADY_USED

    @allure.title('Нельзя создать курьера без обязательного поля {missing_field}')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(
            self, courier_payload, missing_field):
        payload = {key: value for key, value in courier_payload.items() if key != missing_field}

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.CREATE_COURIER_NOT_ENOUGH_DATA
