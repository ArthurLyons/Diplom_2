import pytest
import requests
import allure
from data.urls import Urls
from data.data import ResponseMessage
from helpers.generators import generate_incorrect_id

class TestCreateOreder:
    @allure.title('Создание заказа с авторизацией и с ингредиентами. Ручка: /api/orders')
    @allure.description('Отправляем запрос на создание заказа с токеном авторизации, затем проверяем код ответа и подтвержждение успещного создания заказа')
    def test_create_order_with_authorization(self, setup_unique_user):
        payload = {}
        token = setup_unique_user["access_token"]
        data_ingredients_response = requests.get(Urls.GET_DATA)
        payload["ingredients"] = [data_ingredients_response.json()["data"][0]["_id"], data_ingredients_response.json()["data"][2]["_id"]]
        create_order_response = requests.post(Urls.CREATE_ORDER, json=payload, headers={'Authorization': token})

        assert create_order_response.status_code == 200
        assert create_order_response.json()["success"] == True

    @allure.title('Создание заказа без авторизации. Ручка: /api/orders')
    @allure.description('Отправляем запрос на создание заказа, не передавая в теле запроса токен авторизации, затем проверяем код ответа и подтвержждение успещного создания заказа')
    def test_create_order_without_authorization(self):    
        payload = {}
        data_ingredients_response = requests.get(Urls.GET_DATA)
        payload["ingredients"] = [data_ingredients_response.json()["data"][0]["_id"], data_ingredients_response.json()["data"][2]["_id"],]
        create_order_response = requests.post(Urls.CREATE_ORDER, json=payload)

        assert create_order_response.status_code == 200
        assert create_order_response.json()["success"] == True 

    @allure.title('Создание заказа с авторизацией без ингредиентов. Ручка: /api/orders')
    @allure.description('Отправляем запрос на создание заказа ингредиенты, затем проверяем код ответа и текст ошибки')
    def test_create_order_without_ingredients(self, setup_unique_user):
        payload = {"ingredients": ""}
        token = setup_unique_user["access_token"]
        create_order_response = requests.post(Urls.CREATE_ORDER, json=payload, headers={'Authorization': token})

        assert create_order_response.status_code == 400
        assert create_order_response.json()["message"] == ResponseMessage.CREATE_OREDER_WITHOUT_INGREDIENTS_ERROR

    @allure.title('Создание заказа с неверным хешем ингредиентов. Ручка: /api/orders')
    @allure.description('Отправляем запрос на создание заказа ингредиенты, затем проверяем код ответа и текст ошибки')
    def test_create_order_with_incorrect_hash(self, setup_unique_user):
        payload = {"ingredients": [generate_incorrect_id()]}
        token = setup_unique_user["access_token"]
        create_order_response = requests.post(Urls.CREATE_ORDER, json=payload, headers={'Authorization': token})

        assert create_order_response.status_code == 500