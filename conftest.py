import pytest

from data import ORDER_DATA
from helpers import (
    cancel_order,
    create_order,
    delete_courier_by_credentials,
    generate_courier_payload,
    register_new_courier_and_return_login_password,
)


@pytest.fixture
def courier_payload():
    """Данные нового курьера; если курьер был создан в тесте — удаляется после него."""
    payload = generate_courier_payload()
    yield payload
    delete_courier_by_credentials(payload['login'], payload['password'])


@pytest.fixture
def registered_courier():
    """Зарегистрированный курьер {login, password, firstName}; удаляется после теста."""
    login_pass = register_new_courier_and_return_login_password()
    assert login_pass, 'Не удалось зарегистрировать курьера для теста'
    login, password, first_name = login_pass
    yield {'login': login, 'password': password, 'firstName': first_name}
    delete_courier_by_credentials(login, password)


@pytest.fixture
def courier_login_payload(registered_courier):
    """Логин и пароль зарегистрированного курьера для запроса авторизации."""
    return {'login': registered_courier['login'], 'password': registered_courier['password']}


@pytest.fixture
def create_order_with_cleanup():
    """Создаёт заказ; все созданные в тесте заказы отменяются после него."""
    tracks = []

    def _create_order(payload):
        response = create_order(payload)
        if response.status_code == 201:
            tracks.append(response.json()['track'])
        return response

    yield _create_order
    for track in tracks:
        cancel_order(track)


@pytest.fixture
def created_order(create_order_with_cleanup):
    """Созданный перед тестом заказ; отменяется после теста."""
    response = create_order_with_cleanup(ORDER_DATA)
    assert response.status_code == 201, 'Не удалось создать заказ для теста'
    return response.json()['track']
