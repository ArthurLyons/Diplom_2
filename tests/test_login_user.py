import pytest
import requests
import allure
from data.urls import Urls
from data.data import ResponseMessage
from helpers.generators import user_data_generation

class TestLoginUser:
    @allure.title('Авторизация под существующим пользователем. Ручка: /api/auth/login')
    @allure.description('Создаем пользователя и авторизуемся под ним, затем проверяем код ответа и подтверждение успешного входа')
    def test_login_user_registered_user(self):
        payload = user_data_generation()
        requests.post(Urls.CREATE_USER, json=payload)

        login_user_response = requests.post(Urls.LOGIN_USER, json=payload)

        assert login_user_response.status_code == 200
        assert login_user_response.json()["success"] == True

    @pytest.mark.parametrize('field', ['email', 'password'])
    @allure.title('Авторизация с неверным логином и паролем. Ручка: /api/auth/login')
    @allure.description('Создаем пользователя и пробуем авторизоваться с неверным логином или паролем, затем проверяем код ответа и текст ошибки')
    def test_login_user_incorrect_email_or_password(self, field):
        payload = user_data_generation()
        requests.post(Urls.CREATE_USER, json=payload)
        payload[field] = user_data_generation()[field]

        login_user_response = requests.post(Urls.LOGIN_USER, json=payload)

        assert login_user_response.status_code == 401
        assert login_user_response.json()["message"] == ResponseMessage.LOGIN_USER_WITH_INCORRECT_EMAIL_OR_PASSWORD