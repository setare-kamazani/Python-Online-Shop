from database import *
from discounts import calculate_discounted_price

def add_to_cart(username):

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return
    
    product = products[product_id]

    if product['stock'] <= 0:
        print('This product is out of stock!')
        return

    try:
        quantity = int(input('Enter quantity: '))

        if quantity <= 0:
            print('Quantity must be greater than zero!')
            return

    except ValueError:
        print('Invalid quantity!')
        return

    if username not in carts:
        carts[username] = {}

    current_quantity = carts[username].get(product_id, 0)

    if current_quantity + quantity > product['stock']:
        print('Not enough stock!')
        return

    carts[username][product_id] = current_quantity + quantity

    save_carts(carts)

    print('Product added to cart successfully!')


def view_cart(username):

    if username not in carts or not carts[username]:
        print('Your cart is empty!')
        return

    total = 0
    invalid_products = []

    print('\n------ Your Shopping Cart ------')

    for product_id, quantity in carts[username].items():

        if product_id not in products:
            invalid_products.append(product_id)
            continue

        product = products[product_id]

        unit_price = calculate_discounted_price(product_id)
        subtotal = unit_price * quantity

        total += subtotal

        print(f"\nProduct: {product['name']}")
        print(f"Quantity: {quantity}")
        print(f"Unit Price: {unit_price}")
        print(f"Subtotal: {subtotal}")
        print('-' * 30)

    for product_id in invalid_products:
        del carts[username][product_id]

    if invalid_products:
        save_carts(carts)

    if not carts[username]:
        print('Your cart is empty!')
        return

    print(f'\nTotal Price: {round(total, 2)}')


def remove_from_cart(username):

    if username not in carts or not carts[username]:
        print('Your cart is empty!')
        return

    product_id = input('Enter product ID: ').strip()

    if product_id not in carts[username]:
        print('Product not found in your cart!')
        return

    del carts[username][product_id]

    save_carts(carts)

    print('Product removed from cart!')


def update_cart_quantity(username):

    if username not in carts or not carts[username]:
        print('Your cart is empty!')
        return

    product_id = input('Enter product ID: ').strip()

    if product_id not in carts[username]:
        print('Product not found in your cart!')
        return

    try:
        quantity = int(input('Enter new quantity: '))

        if quantity <= 0:
            print('Quantity must be greater than zero!')
            return

    except ValueError:
        print('Invalid quantity!')
        return

    if product_id not in products:
        print('This product no longer exists!')
        return

    if quantity > products[product_id]['stock']:
        print('Not enough stock!')
        return

    carts[username][product_id] = quantity

    save_carts(carts)

    print('Cart updated successfully!')


def add_to_wishlist(username):

    product_id = input('Enter Product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return

    if username not in wishlists:
        wishlists[username] = []

    if product_id in wishlists[username]:
        print('Product is already in your wishlist!')
        return

    wishlists[username].append(product_id)

    save_wishlists(wishlists)

    print('Product added to wishlist successfully!')


def view_wishlist(username):

    if username not in wishlists or not wishlists[username]:
        print('Your wishlist is empty!')
        return

    print('\n------ Your Wishlist ------')

    for product_id in wishlists[username]:

        if product_id not in products:
            continue

        product = products[product_id]

        print(f"\nID: {product_id}")
        print(f"Name: {product['name']}")
        print(f"Price: {calculate_discounted_price(product_id)}")
        print(f"Stock: {product['stock']}")


def remove_from_wishlist(username):

    if username not in wishlists or not wishlists[username]:
        print('Your wishlist is empty!')
        return

    product_id = input('Enter Product ID: ').strip()

    if product_id not in wishlists[username]:
        print('Product not found in wishlist!')
        return

    wishlists[username].remove(product_id)

    save_wishlists(wishlists)

    print('Product removed successfully!')


def move_to_cart(username):

    if username not in wishlists or not wishlists[username]:
        print('Your wishlist is empty!')
        return

    product_id = input('Enter Product ID: ').strip()

    if product_id not in wishlists[username]:
        print('Product not found in wishlist!')
        return

    if product_id not in products:
        print('This product no longer exists!')
        return

    product = products[product_id]

    if product['stock'] <= 0:
        print('This product is out of stock!')
        return

    try:
        quantity = int(input('Enter quantity: '))

        if quantity <= 0:
            print('Quantity must be greater than zero!')
            return

    except ValueError:
        print('Invalid quantity!')
        return

    if username not in carts:
        carts[username] = {}

    current_quantity = carts[username].get(product_id, 0)

    if current_quantity + quantity > product['stock']:
        print('Not enough stock!')
        return

    carts[username][product_id] = current_quantity + quantity

    save_carts(carts)

    wishlists[username].remove(product_id)
    save_wishlists(wishlists)

    print('Product moved to cart successfully!')


def wishlist_menu(username):

    while True:

        print('\n------ Wishlist ------')
        print('1- Add Product')
        print('2- View Wishlist')
        print('3- Remove Product')
        print('4- Move Product to Cart')
        print('5- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            add_to_wishlist(username)

        elif choice == '2':
            view_wishlist(username)

        elif choice == '3':
            remove_from_wishlist(username)

        elif choice == '4':
            move_to_cart(username)

        elif choice == '5':
            break

        else:
            print('Invalid choice!')


def cart_menu(username):
    while True:
        print('\n------ Shopping Cart ------')
        print('1- Add Product')
        print('2- View Cart')
        print('3- Remove Product')
        print('4- Update Quantity')
        print('5- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            add_to_cart(username)

        elif choice == '2':
            view_cart(username)

        elif choice == '3':
            remove_from_cart(username)

        elif choice == '4':
            update_cart_quantity(username)

        elif choice == '5':
            break

        else:
            print('Invalid choice!')

