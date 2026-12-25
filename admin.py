from database import *
from products import manage_products_menu
from categories import manage_categories_menu
from discounts import manage_discounts_menu
from coupons import manage_coupons_menu
from orders import manage_orders_menu, admin_view_orders
from reviews import admin_manage_reviews
from support import admin_support_menu
from notifications import view_notifications

def review_requests():

    pending_users = []

    for username, user in users.items():

        if user.get('status') == 'pending':
            pending_users.append(username)

    if not pending_users:
        print('There are no pending registration requests.')
        return

    print('\n------ Pending Registration Requests ------')

    for username in pending_users:

        print(f'Username: {username}')
        print(f"Status: {users[username]['status']}")
        print('-' * 35)


def process_request():

    username = input('Enter username: ')

    if username not in users:
        print('User does not exist!')
        return

    if users[username]['status'] != 'pending':
        print('This user has no pending request.')
        return

    print('\n1- Approve')
    print('2- Reject')

    choice = input('Choose an option: ')

    if choice == '1':

        users[username]['status'] = 'active'
        print('User approved successfully!')

    elif choice == '2':

        users[username]['status'] = 'rejected'
        print('User registration rejected.')

    else:
        print('Invalid choice!')
        return

    save_data(users)


def view_users():

    if not users:
        print('There are no registered users.')
        return

    print('\n------ All Users ------')

    for username, user in users.items():

        print(f'Username: {username}')
        print(f"Status: {user['status']}")
        print(f"Banned: {user['is_banned']}")
        print('-' * 35)


def search_user():

    username = input('Enter username to search: ')

    if username not in users:
        print('User not found!')
        return

    user = users[username]

    print('\n------ User Found ------')
    print(f'Username: {username}')
    print(f"Status: {user['status']}")
    print(f"Banned: {user['is_banned']}")
    print(f"Failed Attempts: {user['failed_attempts']}")


def user_details():

    username = input('Enter username: ')

    if username not in users:
        print('User does not exist!')
        return

    user = users[username]

    print('\n------ User Details ------')
    print(f'Username: {username}')
    print(f"Status: {user['status']}")
    print(f"Banned: {user['is_banned']}")
    print(f"Failed Attempts: {user['failed_attempts']}")
    print(f"Lock Until: {user['lock_until']}")


def manage_ban():

    username = input('Enter username: ')

    if username not in users:
        print('User does not exist!')
        return

    user = users[username]

    print('\n1- Ban User')
    print('2- Unban User')

    choice = input('Choose an option: ')

    if choice == '1':

        user['is_banned'] = True
        print('User banned successfully!')

    elif choice == '2':

        user['is_banned'] = False
        print('User unbanned successfully!')

    else:
        print('Invalid choice!')
        return

    save_data(users)


def change_admin_password():

    current_password = input('Enter current password: ')

    if current_password != admin['password']:
        print('Incorrect current password!')
        return

    new_password = input('Enter new password: ')
    confirm_password = input('Confirm new password: ')

    if new_password != confirm_password:
        print('Passwords do not match!')
        return

    if new_password == '':
        print('Password cannot be empty!')
        return

    admin['password'] = new_password
    save_admin(admin)

    print('Admin password changed successfully!')


def manage_users_menu():

    while True:

        print('\n------ Manage Users ------')
        print('1- View All Users')
        print('2- Search User')
        print('3- User Details')
        print('4- Ban / Unban User')
        print('5- Back')

        choice = input('Choose an option: ')

        if choice == '1':
            view_users()

        elif choice == '2':
            search_user()

        elif choice == '3':
            user_details()

        elif choice == '4':
            manage_ban()

        elif choice == '5':
            break

        else:
            print('Invalid choice!')


def admin_sales_report():
    paid_orders = [o for o in orders.values() if o.get('status') not in ('Cancelled', 'Refunded')]
    revenue = sum(float(o.get('amount_paid', o.get('total', 0))) for o in paid_orders)
    print('\n------ Sales Report ------')
    print(f'Total orders: {len(orders)}')
    print(f'Active orders: {len(paid_orders)}')
    print(f'Collected revenue: {revenue:.2f}')
    print(f'Registered users: {len(users)}')
    print(f'Products: {len(products)}')


def admin_view_transactions():
    found = False
    for username, entries in transactions.items():
        for item in entries:
            found = True
            print(f"{username} | {item.get('type')} | {item.get('amount')} | Order: {item.get('order_id', '-')}")
    if not found: print('No transactions.')


def admin_panel():
    while True:
        print('\n------ Admin Panel ------')
        print('1- Review Registration Requests')
        print('2- Manage Users')
        print('3- Change Password')
        print('4- Logout')
        print('5- Products')
        print('6- Categories')
        print('7- Discounts')
        print('8- Coupons')
        print('9- Orders')
        print('10- Approve Reviews')
        print('11- Support Tickets')
        print('12- Sales Report')
        print('13- Transactions')
        print('14- Notifications')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            review_requests()
            if any(u.get('status') == 'pending' for u in users.values()): process_request()
        elif choice == '2': manage_users_menu()
        elif choice == '3': change_admin_password()
        elif choice == '4': print('Admin logged out!'); break
        elif choice == '5': manage_products_menu()
        elif choice == '6': manage_categories_menu()
        elif choice == '7': manage_discounts_menu()
        elif choice == '8': manage_coupons_menu()
        elif choice == '9': manage_orders_menu()
        elif choice == '10': admin_manage_reviews()
        elif choice == '11': admin_support_menu()
        elif choice == '12': admin_sales_report()
        elif choice == '13': admin_view_transactions()
        elif choice == '14': view_notifications('admin')
        else: print('Invalid choice!')

