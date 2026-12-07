import allure
import pytest

from data import ORDER_DATA


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ создаётся с цветом {color}, ответ содержит track')
    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        None,
    ], ids=['black', 'grey', 'black_and_grey', 'without_color'])
    def test_create_order_with_color_returns_track(self, create_order_with_cleanup, color):
        payload = dict(ORDER_DATA)
        if color is not None:
            payload['color'] = color

        response = create_order_with_cleanup(payload)

        assert response.status_code == 201
        assert isinstance(response.json()['track'], int)
