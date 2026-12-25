from database import *
from products import customer_view_products, product_details, customer_search_products, filter_products, sort_products, popular_products
from cart import cart_menu, wishlist_menu
from wallet import wallet_menu
from orders import checkout, view_my_orders, view_transactions, pay_installment, request_order_cancellation
from reviews import add_review, view_product_reviews
from support import create_support_ticket, view_my_tickets
from referrals import referral_menu
from notifications import view_notifications

def sign_up():

    username = input('Enter username: ')
    password = input('Enter password: ')

    if username in users:
        print('This username already exists!')
        return

    users[username] = {
        'password': password,
        'status': 'pending',
        'is_banned': False,
        'failed_attempts': 0,
        'lock_until': None
    }

    save_data(users)

    print('Registration successful!')
    print('Your account is waiting for admin approval.')


def login():

    username = input('Enter username: ')
    password = input('Enter password: ')

    if username not in users:
        print('User does not exist.')
        return

    user = users[username]

    if user.get('lock_until') is not None:

        if time.time() < user['lock_until']:

            remaining_time = int(user['lock_until'] - time.time())

            print(
                f'Account is locked! '
                f'Try again in {remaining_time} seconds.'
            )

            return

        else:
            user['lock_until'] = None
            user['failed_attempts'] = 0
            save_data(users)

    if user.get('is_banned', False):
        print('Your account has been banned!')
        return

    if user.get('status') == 'pending':
        print('Your account is waiting for admin approval.')
        return

    elif user.get('status') == 'rejected':
        print('Your registration request has been rejected.')
        return

    if user['password'] != password:

        user['failed_attempts'] = user.get('failed_attempts', 0) + 1

        print('Incorrect password!')
        print(f"Failed attempts: {user['failed_attempts']}")

        if user['failed_attempts'] >= 3:

            user['lock_until'] = time.time() + 60

            print('Your account has been locked for 60 seconds!')

        save_data(users)

    else:
        user['failed_attempts'] = 0
        save_data(users)

        print('Login successful!')
        print(f'Welcome {username}!')

        customer_panel(username)


def customer_panel(username):
    while True:
        print(f'\n------ Welcome {username} ------')
        print('1- View Products')
        print('2- Product Details')
        print('3- Search')
        print('4- Filter')
        print('5- Sort')
        print('6- Featured')
        print('7- Cart')
        print('8- Wishlist')
        print('9- Wallet')
        print('10- Checkout')
        print('11- My Orders')
        print('12- Transactions')
        print('13- Pay Installments')
        print('14- Request Order Cancellation')
        print('15- Add Review')
        print('16- View Reviews')
        print('17- Support')
        print('18- My Tickets')
        print('19- Referral')
        print('20- Notifications')
        print('21- Logout')
        choice = input('Choose an option: ').strip()
        actions = {
            '1': customer_view_products, '2': product_details, '3': customer_search_products,
            '4': filter_products, '5': sort_products, '6': popular_products,
            '7': lambda: cart_menu(username), '8': lambda: wishlist_menu(username),
            '9': lambda: wallet_menu(username), '10': lambda: checkout(username),
            '11': lambda: view_my_orders(username), '12': lambda: view_transactions(username),
            '13': lambda: pay_installment(username), '14': lambda: request_order_cancellation(username),
            '15': lambda: add_review(username), '16': view_product_reviews,
            '17': lambda: create_support_ticket(username), '18': lambda: view_my_tickets(username),
            '19': lambda: referral_menu(username), '20': lambda: view_notifications(username)
        }
        if choice == '21':
            print('Logged out successfully!'); break
        action = actions.get(choice)
        if action: action()
        else: print('Invalid choice!')

