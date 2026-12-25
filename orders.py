from database import *
from discounts import calculate_discounted_price
from wallet import get_wallet
from notifications import notify

def view_my_orders(username):

    user_orders = {
        oid: order
        for oid, order in orders.items()
        if order['username'] == username
    }

    if not user_orders:
        print('You have no orders yet!')
        return

    print('\n------ My Orders ------')

    for order_id, order in user_orders.items():

        print(f'\nOrder ID: {order_id}')
        print(f"Total: {order['total']}")
        print(f"Status: {order['status']}")
        print(f"Payment: {order['payment_method']}")
        print('-' * 35)

    order_details(username)


def order_details(username):

    order_id = input('\nEnter Order ID to see details (or Enter to go back): ').strip()

    if not order_id:
        return

    if order_id not in orders:
        print('Order not found!')
        return

    order = orders[order_id]

    if order['username'] != username:
        print('You cannot access this order!')
        return

    print('\n------ Order Details ------')
    print(f'Order ID: {order_id}')
    print(f"Status: {order['status']}")
    print(f"Total: {order['total']}")

    for product_id, item in order['items'].items():

        product_name = products.get(
            product_id, {}
        ).get('name', 'Deleted Product')

        print(f'\nProduct: {product_name}')
        print(f"Quantity: {item['quantity']}")
        print(f"Unit Price: {item['unit_price']}")
        print(
            f"Subtotal: "
            f"{item['quantity'] * item['unit_price']}"
        )


def view_transactions(username):

    if username not in transactions or not transactions[username]:
        print('No transactions found!')
        return

    print('\n------ Transaction History ------')

    for transaction in transactions[username]:

        print(f"\nType: {transaction['type']}")
        print(f"Amount: {transaction['amount']}")

        if 'order_id' in transaction:
            print(f"Order ID: {transaction['order_id']}")

        if 'description' in transaction:
            print(f"Description: {transaction['description']}")

        print('-' * 35)


def admin_view_orders():

    if not orders:
        print('No orders available!')
        return

    print('\n------ All Orders ------')

    for order_id, order in orders.items():

        print(f'\nOrder ID: {order_id}')
        print(f"Customer: {order['username']}")
        print(f"Total: {order['total']}")
        print(f"Status: {order['status']}")

        print('Products:')

        for product_id, item in order['items'].items():

            product_name = products.get(
                product_id, {}
            ).get('name', 'Deleted Product')

            print(
                f"{product_name} | "
                f"Quantity: {item['quantity']}"
            )

        print('-' * 35)


def manage_orders_menu():
    while True:
        print('\n------ Order Management ------')
        print('1- View All Orders  2- Process Cancellation Requests  3- Back')
        choice = input('Choose an option: ').strip()
        if choice == '1': admin_view_orders()
        elif choice == '2': admin_process_cancellation()
        elif choice == '3': break
        else: print('Invalid choice!')


def checkout(username):

    cart = carts.get(username, {})

    if not cart:
        print('Your cart is empty!')
        return
    
    order_items = {}
    subtotal = 0

    for pid, quantity in list(cart.items()):

        if pid not in products:
            print(f'Product {pid} no longer exists!')
            return
        if not isinstance(quantity, int) or quantity <= 0 or quantity > products[pid]['stock']:
            print(f"Invalid quantity or insufficient stock for {products[pid]['name']}!")
            return
        
        unit_price = calculate_discounted_price(pid)
        order_items[pid] = {'quantity': quantity, 'unit_price': unit_price}
        subtotal += unit_price * quantity

    subtotal = round(subtotal, 2)
    code = input('Coupon code (press Enter to skip): ').strip().upper()
    discount = 0

    if code:
        discount_value = coupon_discount(username, code, subtotal)
        if discount_value is None:
            return
        discount = discount_value

    total = round(subtotal - discount, 2)
    print(f'Subtotal: {subtotal:.2f}')
    print(f'Coupon discount: {discount:.2f}')
    print(f'Total: {total:.2f}')
    print('1- Pay in full from wallet')
    print('2- Pay in 3 installments from wallet')

    method = input('Choose payment method: ').strip()

    if method not in ('1', '2'):
        print('Checkout cancelled.')
        return
    
    balance = get_wallet(username)

    first_payment = total if method == '1' else round(total / 3, 2)

    if balance < first_payment:
        print(f'Insufficient balance. Required now: {first_payment:.2f}; balance: {balance:.2f}')
        return
    if input('Confirm purchase? (y/n): ').strip().lower() != 'y':
        print('Checkout cancelled.')
        return

    for pid, item in order_items.items():
        products[pid]['stock'] -= item['quantity']

    wallets[username] = round(balance - first_payment, 2)
    numbers = [int(oid[1:]) for oid in orders if oid.startswith('O') and oid[1:].isdigit()]
    order_id = f"O{max(numbers, default=0) + 1:03d}"
    paid_installments = 1 if method == '2' else 1
    installment_count = 3 if method == '2' else 1
    remaining = round(total - first_payment, 2)

    orders[order_id] = {
        'username': username, 'items': order_items, 'subtotal': subtotal,
        'coupon_code': code or None, 'discount': discount, 'total': total,
        'amount_paid': first_payment, 'amount_due': remaining,
        'installments_total': installment_count, 'installments_paid': paid_installments,
        'status': 'Paid' if remaining == 0 else 'Partially Paid',
        'payment_method': 'Wallet' if method == '1' else 'Wallet installments',
        'cancel_requested': False
    }

    if code:
        coupons[code].setdefault('used_by', []).append(username)
        save_coupons(coupons)
    transactions.setdefault(username, []).append({
        'type': 'purchase' if remaining == 0 else 'installment_payment',
        'amount': first_payment, 'order_id': order_id,
        'description': 'Order payment'
    })

    carts[username] = {}

    save_products(products); save_wallets(wallets); save_orders(orders)
    save_transactions(transactions); save_carts(carts)

    notify(username, f'Order {order_id} created. Amount paid: {first_payment:.2f}.')
    print(f'Order created successfully: {order_id}')
    print(f'Remaining wallet balance: {wallets[username]:.2f}')

    if remaining:
        print(f'Amount due in future installments: {remaining:.2f}')


def pay_installment(username):

    order_id = input('Order ID: ').strip().upper()
    order = orders.get(order_id)

    if not order or order.get('username') != username:
        print('Order not found.')
        return
    
    due = round(float(order.get('amount_due', 0)), 2)

    if due <= 0:
        print('This order has no unpaid installments.')
        return
    
    installment_count = order.get('installments_total', 1)
    remaining_parts = max(1, installment_count - order.get('installments_paid', 1))
    amount = due if remaining_parts == 1 else round(due / remaining_parts, 2)
    balance = get_wallet(username)
    print(f'Next installment: {amount:.2f}')

    if balance < amount:
        print('Insufficient wallet balance. Please top up your wallet.')
        return
    
    if input('Pay this installment? (y/n): ').strip().lower() != 'y':
        return

    wallets[username] = round(balance - amount, 2)
    order['amount_paid'] = round(order.get('amount_paid', 0) + amount, 2)
    order['amount_due'] = round(due - amount, 2)
    order['installments_paid'] = order.get('installments_paid', 1) + 1

    if order['amount_due'] <= 0.001:
        order['amount_due'] = 0
        order['status'] = 'Paid'

    transactions.setdefault(username, []).append({'type': 'installment_payment', 'amount': amount, 'order_id': order_id})
    save_wallets(wallets); save_orders(orders); save_transactions(transactions)

    notify(username, f'Installment for order {order_id} paid: {amount:.2f}.')
    print('Installment paid successfully.')


def request_order_cancellation(username):

    order_id = input('Order ID to cancel: ').strip().upper()
    order = orders.get(order_id)

    if not order or order.get('username') != username:
        print('Order not found.')
        return
    
    if order.get('status') in ('Cancelled', 'Refunded'):
        print('This order is already cancelled.')
        return
    
    if order.get('cancel_requested'):
        print('A cancellation request already exists.')
        return
    
    order['cancel_requested'] = True
    order['status_before_cancel_request'] = order.get('status')
    save_orders(orders)

    notify('admin', f'Cancellation requested for order {order_id} by {username}.')
    print('Cancellation request sent to admin.')


def admin_process_cancellation():

    pending = [(oid, o) for oid, o in orders.items() if o.get('cancel_requested')]

    if not pending:
        print('No cancellation requests.')
        return
    
    for oid, order in pending:
        print(f"{oid} | Customer: {order['username']} | Total: {order['total']} | Paid: {order.get('amount_paid', order['total'])}")
    oid = input('Enter order ID to process (Enter to return): ').strip().upper()

    if not oid:
        return
    
    order = orders.get(oid)

    if not order or not order.get('cancel_requested'):
        print('No pending request for this order.')
        return
    
    action = input('Approve cancellation? (y/n): ').strip().lower()

    if action != 'y':
        order['cancel_requested'] = False
        order['status'] = order.pop('status_before_cancel_request', order.get('status', 'Paid'))
        save_orders(orders)
        notify(order['username'], f'Cancellation request for {oid} was rejected.')
        print('Request rejected.')
        return
    
    for pid, item in order.get('items', {}).items():
        if pid in products:
            products[pid]['stock'] += item['quantity']

    refund = float(order.get('amount_paid', order['total']))
    username = order['username']
    wallets[username] = round(float(wallets.get(username, 0)) + refund, 2)
    order['status'] = 'Cancelled'
    order['cancel_requested'] = False
    order['amount_due'] = 0

    transactions.setdefault(username, []).append({'type': 'refund', 'amount': refund, 'order_id': oid, 'description': 'Order cancellation refund'})
    save_products(products); save_wallets(wallets); save_orders(orders); save_transactions(transactions)
    
    notify(username, f'Order {oid} cancelled. Refund: {refund:.2f}.')
    print('Order cancelled and refund issued.')

