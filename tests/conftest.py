import pytest
import requests
from helpers.generators import user_data_generation
from helpers.api_requests import get_access_token, delete_user
from data.urls import Urls

@pytest.fixture
def setup_unique_user():
    user_data = user_data_generation()
    requests.post(Urls.CREATE_USER, json=user_data)
    access_token = get_access_token(user_data["email"], user_data["password"])
    token = access_token.split(' ')[1] if ' ' in access_token else access_token
    user_data["access_token"] = token

    yield user_data

    delete_user(user_data["email"], user_data["password"])