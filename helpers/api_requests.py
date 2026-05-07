import pytest
import requests
from data.urls import Urls

def get_access_token(email, password):
    payload = {"email": email, "password": password}
    login_user_response = requests.post(Urls.LOGIN_USER, json=payload)
    access_token = login_user_response.json()["accessToken"]
    return access_token

def delete_user(email, password):
    token = get_access_token(email, password)
    payload = {"email": email, "password": password}
    requests.get(Urls.DELETE_USER, json=payload, headers={'Authorization': token})