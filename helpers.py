import random
import string

import allure
import requests

from data import Urls


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    return {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'firstName': generate_random_string(),
    }


@allure.step('Создать курьера')
def create_courier(payload):
    return requests.post(Urls.COURIER, json=payload)


@allure.step('Авторизовать курьера')
def login_courier(payload):
    return requests.post(Urls.COURIER_LOGIN, json=payload)


@allure.step('Удалить курьера с id {courier_id}')
def delete_courier(courier_id):
    return requests.delete(f'{Urls.COURIER}/{courier_id}')


def delete_courier_by_credentials(login, password):
    response = login_courier({'login': login, 'password': password})
    if response.status_code == 200:
        delete_courier(response.json()['id'])


# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass


@allure.step('Создать заказ')
def create_order(payload):
    return requests.post(Urls.ORDERS, json=payload)


@allure.step('Отменить заказ с трек-номером {track}')
def cancel_order(track):
    return requests.put(Urls.ORDERS_CANCEL, params={'track': track})


@allure.step('Получить список заказов')
def get_orders(params=None):
    return requests.get(Urls.ORDERS, params=params)
