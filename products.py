from database import *
from discounts import get_discount_percentage, calculate_discounted_price

def add_product():

    product_id = input('Enter product ID: ')

    if product_id in products:
        print('This product ID already exists!')
        return

    name = input('Enter product name: ')
    description = input('Enter product description: ')
    try: 
        price = float(input('Enter product price: '))
        stock = int(input('Enter product stock: '))
    except ValueError:
        print('Invalid price or stock!')
        return

    category = input('Enter product category: ').strip()

    if not category:
        print('Category cannot be empty!')
        return

    if price <= 0:
        print('Price must be greater than zero!')
        return

    if stock < 0:
        print('Stock cannot be negative!')
        return

    products[product_id] = {
        'name': name,
        'description': description,
        'price': price,
        'stock': stock,
        'category': category
    }

    save_products(products)

    print('Product added successfully!')


def view_products():

    if not products:
        print('There are no products available!')
        return
    
    print('\n------All Products-------')

    for product_id, product in products.items():
        print(f'Product ID: {product_id}')
        print(f"Name: {product['name']}")
        print(f"Description: {product['description']}")
        print(f"Price: {product['price']}")
        print(f"Stock: {product['stock']}")
        print(f"Category: {product['category']}")
        print('-'*40)


def search_product():
    if not products:
        print('There are no products available.')
        return
    
    search_value = input('Enter product ID or name: ').strip()

    found = False

    for product_id, product in products.items():
        if(
            product_id.lower() == search_value.lower()
            or product['name'].lower() == search_value.lower()
        ):
            print('\n------ Product Found ------')
            print(f'Product ID: {product_id}')
            print(f"Name: {product['name']}")
            print(f"Description: {product['description']}")
            print(f"Price: {product['price']}")
            print(f"Stock: {product['stock']}")
            print(f"Category: {product['category']}")

            found = True
            break
    
    if not found:
        print('Product not found!')


def edit_product():

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return

    product = products[product_id]

    print('\n------ Edit Product ------')
    print('1- Edit Name')
    print('2- Edit Description')
    print('3- Edit Price')
    print('4- Edit Stock')
    print('5- Edit Category')

    choice = input('Choose an option: ')

    if choice == '1':
        new_name = input('Enter new name: ').strip()

        if not new_name:
            print('Name cannot be empty!')
            return
        
        product['name'] = new_name
    
    elif choice == '2':
        new_description = input('Enter new description: ').strip()
        product['description'] = new_description

    elif choice == '3':
        try:
            new_price = float(input('Enter new price: '))

            if new_price <= 0:
                print('Price must be greater than zero!')
                return

            product['price'] = new_price
        
        except ValueError:
            print('Invalid Price!')
            return

    elif choice == '4':
        try:
            new_stock = int(input('Enter new stock: '))

            if new_stock < 0:
                print('Stock cannot be negative!')
                return
            
            product['stock'] = new_stock

        except ValueError:
            print('Invalid stock!')
            return
    
    elif choice == '5':
        new_category = input('Enter new category: ').strip()

        if not new_category:
            print('Category cannot be empty!')
            return
        
        product['category'] = new_category
    
    else:
        print('Invalid choice!')
        return

    save_products(products)

    print('Product updated successfully!')


def remove_product():

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return
    
    confirm = input('Are you sure you want to delete this product? (y/n)')

    if confirm.lower() == 'y':

        del products[product_id]
        save_products(products)
        print('Product removed successfully!')
    
    else:
        print('Operation cancelled!')


def increase_stock():

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return
    
    try:
        quantity = int(input('Enter quantity to add: '))

        if quantity <= 0:
            print('Quantity must be greater than zero!')
            return
        
        products[product_id]['stock'] += quantity

        save_products(products)

        print('Stock increased successfully!')
        print(f"New stock: {products[product_id]['stock']}")
    
    except ValueError:
        print('Invalid quantity!')


def decrease_stock():

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return
    
    try:
        quantity = int(input('Enter quantity to remove: '))

        if quantity <= 0:
            print('Quantity must be greater than zero!')
            return
        current_stock = products[product_id]['stock']

        if quantity > current_stock:
            print('Not enough stock!')
            return
        
        products[product_id]['stock'] -= quantity

        save_products(products)

        print('Stock decreased successfully!')
        print(f"New stock: {products[product_id]['stock']}")
    
    except ValueError:
        print('Invalid Quantity!')


def inventory_report():

    if not products:
        print('There are no products available!')
        return

    total_products = len(products)
    total_stock = 0
    out_of_stock = []

    for product_id, product in products.items():

        total_stock += product['stock']

        if product['stock'] == 0:
            out_of_stock.append(product_id) 

    print('\n------ Inventory Report ------')

    print(f'Total Products: {total_products}')
    print(f'Total Stock: {total_stock}')

    print('\n------ Out of Stock Products ------')

    if out_of_stock:

        for product_id in out_of_stock:
            print(
                f"{product_id} - "
                f"{products[product_id]['name']}"
            )

    else:
        print('All products are available!')


def customer_view_products():

    if not products:
        print('No products available!')
        return

    print('\n------ Available Products ------')

    for product_id, product in products.items():

        percentage = get_discount_percentage(product_id)
        final_price = calculate_discounted_price(product_id)

        print(f"\nID: {product_id}")
        print(f"Name: {product['name']}")
        print(f"Original Price: {product['price']}")

        if percentage > 0:
            print(f"Discount: {percentage}%")
            print(f"Final Price: {final_price}")
        else:
            print(f"Price: {final_price}")

        print(f"Stock: {product['stock']}")
        print(f"Category: {product['category']}")
        print('-' * 35)


def product_details():

    product_id = input('Enter product ID: ').strip()

    if product_id not in products:
        print('Product not found!')
        return

    product = products[product_id]

    percentage = get_discount_percentage(product_id)

    print('\n------ Product Details ------')
    print(f"ID: {product_id}")
    print(f"Name: {product['name']}")
    print(f"Description: {product['description']}")
    print(f"Original Price: {product['price']}")

    if percentage > 0:
        print(f"Discount: {percentage}%")
        print(f"Final Price: {calculate_discounted_price(product_id)}")
    else:
        print(f"Price: {product['price']}")

    print(f"Stock: {product['stock']}")
    print(f"Category: {product['category']}")


def customer_search_products():

    keyword = input('Enter product name or ID: ').strip().lower()

    found = False

    for product_id, product in products.items():

        if (
            keyword in product_id.lower()
            or keyword in product['name'].lower()
        ):

            print(f"\n{product_id} - {product['name']}")
            print(f"Price: {calculate_discounted_price(product_id)}")
            print(f"Stock: {product['stock']}")

            found = True

    if not found:
        print('No matching products found!')


def filter_products():

    print('\n1- Filter by Category')
    print('2- Filter by Maximum Price')
    print('3- Show Available Products')
    print('4- Show Out of Stock Products')

    choice = input('Choose an option: ').strip()

    filtered = {}

    if choice == '1':

        category = input('Enter category name: ').strip().lower()

        filtered = {
            pid: p for pid, p in products.items()
            if p['category'].lower() == category
        }

    elif choice == '2':

        try:
            max_price = float(input('Enter maximum price: '))
        except ValueError:
            print('Invalid price!')
            return

        if max_price < 0:
            print('Price cannot be negative!')
            return

        filtered = {
            pid: p for pid, p in products.items()
            if calculate_discounted_price(pid) <= max_price
        }

    elif choice == '3':

        filtered = {
            pid: p for pid, p in products.items()
            if p['stock'] > 0
        }

    elif choice == '4':

        filtered = {
            pid: p for pid, p in products.items()
            if p['stock'] == 0
        }

    else:
        print('Invalid choice!')
        return

    if not filtered:
        print('No products found!')
        return

    for pid, product in filtered.items():
        print(
            f"{pid} - {product['name']} | "
            f"Price: {calculate_discounted_price(pid)} | "
            f"Stock: {product['stock']}"
        )


def sort_products():

    if not products:
        print('No products available!')
        return

    print('\n1- Price: Low to High')
    print('2- Price: High to Low')
    print('3- Name: A to Z')

    choice = input('Choose an option: ').strip()

    if choice == '1':
        sorted_products = sorted(
            products.items(),
            key=lambda item: calculate_discounted_price(item[0])
        )

    elif choice == '2':
        sorted_products = sorted(
            products.items(),
            key=lambda item: calculate_discounted_price(item[0]),
            reverse=True
        )

    elif choice == '3':
        sorted_products = sorted(
            products.items(),
            key=lambda item: item[1]['name'].lower()
        )

    else:
        print('Invalid choice!')
        return

    for pid, product in sorted_products:
        print(
            f"{pid} - {product['name']} | "
            f"{calculate_discounted_price(pid)}"
        )


def popular_products():

    if not products:
        print('No products available!')
        return

    sorted_products = sorted(
        products.items(),
        key=lambda item: item[1]['stock'],
        reverse=True
    )

    print('\n------ Featured Products ------')

    for pid, product in sorted_products[:5]:
        print(
            f"{product['name']} | "
            f"Price: {calculate_discounted_price(pid)} | "
            f"Stock: {product['stock']}"
        )

    print('\nNote: Products are currently sorted by stock, not sales.')


def manage_products_menu():
    while True:
        print('\n------ Product Management ------')
        print('1- Add Product')
        print('2- View Products')
        print('3- Search Product')
        print('4- Edit Product')
        print('5- Remove Product')
        print('6- Increase Stock')
        print('7- Decrease Stock')
        print('8- Inventory Report')
        print('9- Back')

        choice = input('Choose an option: ')

        if choice == '1':
            add_product()
        
        elif choice == '2':
            view_products()

        elif choice == '3':
            search_product()

        elif choice == '4':
            edit_product()
        
        elif choice == '5':
            remove_product()
        
        elif choice == '6':
            increase_stock()

        elif choice == '7':
            decrease_stock()
        
        elif choice == '8':
            inventory_report()

        elif choice == '9':
            break

        else:
            print('This feature is not implemented yet.')

