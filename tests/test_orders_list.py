import allure

from helpers import get_orders


@allure.feature('Список заказов')
class TestOrdersList:

    @allure.title('В тело ответа возвращается список заказов')
    def test_get_orders_returns_orders_list(self, created_order):
        response = get_orders({'limit': 10, 'page': 0})

        assert response.status_code == 200
        orders = response.json()['orders']
        assert isinstance(orders, list)
        assert len(orders) > 0
