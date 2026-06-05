import random
import string
import requests
from data import BASE_URL, REGISTER_ENDPOINT
from faker import Faker

fake = Faker(locale="ru_RU")


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_new_user_data():
    """Генерирует случайные данные для нового пользователя."""
    return {
        "email": fake.email(),
        "password": generate_random_string(8),
        "name": fake.first_name()
    }


def create_user_via_api():
    """Создаёт пользователя через API и возвращает данные и токен."""
    user_data = generate_new_user_data()
    response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
    
    if response.status_code == 200:
        user_data['accessToken'] = response.json().get('accessToken')
        return user_data
    return None