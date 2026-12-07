BASE_URL = 'https://qa-scooter.education-services.ru/api/v1'


class Urls:
    COURIER = f'{BASE_URL}/courier'
    COURIER_LOGIN = f'{BASE_URL}/courier/login'
    ORDERS = f'{BASE_URL}/orders'
    ORDERS_CANCEL = f'{BASE_URL}/orders/cancel'


class Messages:
    CREATE_COURIER_NOT_ENOUGH_DATA = 'Недостаточно данных для создания учетной записи'
    LOGIN_ALREADY_USED = 'Этот логин уже используется. Попробуйте другой.'
    LOGIN_NOT_ENOUGH_DATA = 'Недостаточно данных для входа'
    ACCOUNT_NOT_FOUND = 'Учетная запись не найдена'


ORDER_DATA = {
    'firstName': 'Иван',
    'lastName': 'Петров',
    'address': 'Москва, ул. Ленина, д. 10, кв. 25',
    'metroStation': 7,
    'phone': '+79161234567',
    'rentTime': 3,
    'deliveryDate': '2026-12-15',
    'comment': 'Позвоните за час до доставки',
}
