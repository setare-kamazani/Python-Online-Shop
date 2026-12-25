from database import *

def add_discount():

    print('\n------ Add Discount ------')
    print('1- Product Discount')
    print('2- Category Discount')
    print('3- Store Discount')

    choice = input('Choose discount type: ').strip()

    if choice == '1':
        discount_type = 'product'
        target = input('Enter product ID: ').strip()

        if target not in products:
            print('Product not found!')
            return

    elif choice == '2':
        discount_type = 'category'
        target = input('Enter category name: ').strip()

        if not target:
            print('Category name cannot be empty!')
            return

        if not any(
            category['name'].lower() == target.lower()
            for category in categories.values()
        ):
            print('Category not found!')
            return

    elif choice == '3':
        discount_type = 'store'
        target = 'all'

    else:
        print('Invalid choice!')
        return

    for discount in discounts.values():
        if (
            discount['type'] == discount_type
            and discount['target'].lower() == target.lower()
        ):
            print('A discount already exists for this target!')
            return

    try:
        percentage = float(input('Enter discount percentage: '))

        if not 0 < percentage <= 100:
            print('Discount must be between 1 and 100!')
            return

    except ValueError:
        print('Invalid percentage!')
        return

    numbers = [
        int(did[1:])
        for did in discounts
        if did.startswith('D') and did[1:].isdigit()
    ]

    discount_id = f'D{max(numbers, default=0) + 1:03d}'

    discounts[discount_id] = {
        'type': discount_type,
        'target': target,
        'percentage': percentage,
        'is_active': True
    }

    save_discounts(discounts)

    print('Discount added successfully!')
    print(f'Discount ID: {discount_id}')


def view_discounts():

    if not discounts:
        print('No discounts available!')
        return

    print('\n------ All Discounts ------')

    for discount_id, discount in discounts.items():

        print(f"Discount ID: {discount_id}")
        print(f"Type: {discount['type']}")
        print(f"Target: {discount['target']}")
        print(f"Percentage: {discount['percentage']}%")
        print(f"Active: {discount['is_active']}")
        print('-' * 35)


def toggle_discount():

    discount_id = input('Enter discount ID: ').strip()

    if discount_id not in discounts:
        print('Discount not found!')
        return

    discounts[discount_id]['is_active'] = (
        not discounts[discount_id]['is_active']
    )

    save_discounts(discounts)

    print('Discount status changed successfully!')


def delete_discount():

    discount_id = input('Enter discount ID: ').strip()

    if discount_id not in discounts:
        print('Discount not found!')
        return

    del discounts[discount_id]

    save_discounts(discounts)

    print('Discount deleted successfully!')


def get_discount_percentage(product_id):

    if product_id not in products:
        return 0

    product = products[product_id]
    applicable_discounts = []

    for discount in discounts.values():

        if not discount['is_active']:
            continue

        if discount['type'] == 'store':
            applicable_discounts.append(discount['percentage'])

        elif (
            discount['type'] == 'product'
            and discount['target'] == product_id
        ):
            applicable_discounts.append(discount['percentage'])

        elif (
            discount['type'] == 'category'
            and discount['target'].lower()
            == product['category'].lower()
        ):
            applicable_discounts.append(discount['percentage'])

    return max(applicable_discounts, default=0)


def calculate_discounted_price(product_id):

    product = products[product_id]

    percentage = get_discount_percentage(product_id)

    final_price = product['price'] * (1 - percentage / 100)

    return round(final_price, 2)


def manage_discounts_menu():

    while True:

        print('\n------ Discount Management ------')
        print('1- Add Discount')
        print('2- View Discounts')
        print('3- Enable / Disable Discount')
        print('4- Delete Discount')
        print('5- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            add_discount()

        elif choice == '2':
            view_discounts()

        elif choice == '3':
            toggle_discount()

        elif choice == '4':
            delete_discount()

        elif choice == '5':
            break

        else:
            print('Invalid choice!')

