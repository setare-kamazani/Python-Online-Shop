
import os
import json
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, 'json_data')

os.makedirs(DATA_DIR, exist_ok=True)


def get_file_path(filename):
    return os.path.join(DATA_DIR, filename)

def load_json_file(filename, default):
    file_path = get_file_path(filename)

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data if isinstance(data, (dict, list)) else default.copy()

    except FileNotFoundError:
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(default, file, indent=4, ensure_ascii=False)

        return default.copy()

    except json.JSONDecodeError:
        raise ValueError(
            f'{filename} contains invalid JSON. Fix or reset this file.'
        )


def save_json_file(filename, data):
    file_path = get_file_path(filename)

    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

users = load_json_file('users.json', {})

admin = load_json_file(
    'admin.json',
    {'username': 'admin', 'password': 'admin123'}
)

products = load_json_file('products.json', {})
categories = load_json_file('categories.json', {})
discounts = load_json_file('discounts.json', {})
carts = load_json_file('carts.json', {})
wishlists = load_json_file('wishlists.json', {})
coupons = load_json_file('coupons.json', {})
orders = load_json_file('orders.json', {})
wallets = load_json_file('wallets.json', {})
transactions = load_json_file('transactions.json', {})
reviews = load_json_file('reviews.json', {})
support_tickets = load_json_file('support_tickets.json', {})
referrals = load_json_file('referrals.json', {})
notifications = load_json_file('notifications.json', {})
