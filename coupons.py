from database import *

def add_coupon():

    code = input('Enter coupon code: ').strip().upper()

    if not code:
        print('Coupon code cannot be empty!')
        return

    if code in coupons:
        print('Coupon already exists!')
        return

    try:
        percentage = float(input('Enter discount percentage: '))

        if not 0 < percentage <= 100:
            print('Invalid percentage!')
            return

    except ValueError:
        print('Invalid percentage!')
        return

    coupons[code] = {
        'percentage': percentage,
        'is_active': True,
        'used_by': []
    }

    save_coupons(coupons)

    print('Coupon created successfully!')


def view_coupons():

    if not coupons:
        print('No coupons available!')
        return

    for code, coupon in coupons.items():

        print(f"\nCode: {code}")
        print(f"Discount: {coupon['percentage']}%")
        print(f"Active: {coupon['is_active']}")
        print(f"Used by: {coupon['used_by']}")


def toggle_coupon():

    code = input('Enter coupon code: ').strip().upper()

    if code not in coupons:
        print('Coupon not found!')
        return

    coupons[code]['is_active'] = not coupons[code]['is_active']

    save_coupons(coupons)

    print('Coupon status updated!')


def manage_coupons_menu():

    while True:

        print('\n------ Coupon Management ------')
        print('1- Add Coupon')
        print('2- View Coupons')
        print('3- Enable / Disable Coupon')
        print('4- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            add_coupon()

        elif choice == '2':
            view_coupons()

        elif choice == '3':
            toggle_coupon()

        elif choice == '4':
            break

        else:
            print('Invalid choice!')

