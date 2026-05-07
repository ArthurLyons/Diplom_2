import random
import string

def user_data_generation():
    
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    email = generate_random_string(6)
    password = generate_random_string(6)
    name = generate_random_string(6)

    user_data = {
        "email": f'{email}@yandex.ru',
        "password": password,
        "name": name
    }

    return user_data

def generate_incorrect_id(length=24):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))