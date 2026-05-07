import requests
import allure
from data.urls import Urls
from data.data import ResponseMessage
from helpers.generators import user_data_generation

class TestCreateUser:
    @allure.title('Создание уникального пользователя. Ручка: /api/auth/register')
    @allure.description('Отправляем запрос на создание уникального пользователя, затем проверям код ответа и наличичие успешного подтверждения')
    def test_create_user_unique_user(self):
        payload = user_data_generation()
        create_user_response = requests.post(Urls.CREATE_USER, json=payload)

        assert create_user_response.status_code == 200
        assert create_user_response.json()["success"] == True

    @allure.title('Создание уже зарегистрированного пользователя. Ручка: /api/auth/register')
    @allure.description('Отправляем запрос на регистрацию зарегистрированного пользователя с такими же данными, затем проверям код ответа и текст ошибки')
    def test_create_user_registered_user(self):
        payload = user_data_generation()
        requests.post(Urls.CREATE_USER, json=payload)
        create_registered_user_response = requests.post(Urls.CREATE_USER, json=payload)

        assert create_registered_user_response.status_code == 403
        assert create_registered_user_response.json()["message"] == ResponseMessage.CREATE_REGISTERED_USER_ERROR

    @allure.title('Создание пользователя без обязательного поля email. Ручка: /api/auth/register')
    @allure.description('')
    def test_create_user_without_email(self):
        payload = user_data_generation()
        del payload['email']

        create_user_response = requests.post(Urls.CREATE_USER, json=payload)

        assert create_user_response.status_code == 403
        assert create_user_response.json()["message"] == ResponseMessage.CREATE_USER_WITHOUT_REQUIRED_FIELD