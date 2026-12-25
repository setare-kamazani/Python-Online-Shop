from database import *

def get_wallet(username):

    if username not in wallets:
        wallets[username] = 0
        save_wallets(wallets)

    return wallets[username]


def top_up_wallet(username):

    try:
        amount = float(input('Enter amount to deposit: '))

        if amount <= 0:
            print('Amount must be greater than zero!')
            return

    except ValueError:
        print('Invalid amount!')
        return

    get_wallet(username)

    wallets[username] += amount
    save_wallets(wallets)

    if username not in transactions:
        transactions[username] = []

    transactions[username].append({
        'type': 'deposit',
        'amount': amount,
        'description': 'Wallet top-up'
    })

    save_transactions(transactions)

    print('Wallet charged successfully!')
    print(f"Balance: {wallets[username]}")


def view_wallet(username):

    balance = get_wallet(username)

    print('\n------ My Wallet ------')
    print(f'Balance: {balance}')


def wallet_menu(username):

    while True:

        print('\n------ Wallet Menu ------')
        print('1- View Balance')
        print('2- Top Up Wallet')
        print('3- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            view_wallet(username)

        elif choice == '2':
            top_up_wallet(username)

        elif choice == '3':
            break

        else:
            print('Invalid choice!')

