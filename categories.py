from database import *

def add_category():
    
    name = input('Enter category name: ').strip()

    if not name:
        print('Category name cannot be empty!')
        return
    
    parent_id = input(
        'Enter parent category ID (leave empty for main category): '
    ).strip()

    if parent_id == '':
        parent_id = None
    elif parent_id not in categories:
        print('Parent category not found!')
        return

    for category in categories.values():
        if category['name'].lower() == name.lower():
            print('Category already exists!')
            return

    numbers = [
    int(cid[1:])
    for cid in categories
    if cid.startswith('C') and cid[1:].isdigit()
]

    next_id = max(numbers, default=0) + 1

    category_id = f'C{next_id:03d}'

    categories[category_id] = {
        'name': name,
        'parent_id': parent_id
    }

    save_categories(categories)

    print('Category added successfully!')
    print(f'Category ID: {category_id}')


def show_category_tree(parent_id=None, level=0):

    for category_id, category in categories.items():

        if category['parent_id'] == parent_id:
            indentation = '    ' * level

            print(
                f"{indentation}- {category['name']} ({category_id})"
            )

            show_category_tree(category_id, level+1)


def view_categories():
    if not categories:
        print('No categories available!')
        return
    print('\n------Category Tree------')
    show_category_tree()


def delete_category():

    category_id = input('Enter category ID: ').strip()

    if category_id not in categories:
        print('Category not found!')
        return

    for category in categories.values():
        if category['parent_id'] == category_id:
            print('Cannot delete category with subcategories!')
            return

    category_name = categories[category_id]['name']

    for product in products.values():
        if product['category'].lower() == category_name.lower():
            print('Cannot delete category assigned to products!')
            return

    del categories[category_id]

    save_categories(categories)

    print('Category deleted successfully!')


def rename_category():

    category_id = input('Enter category ID: ').strip()

    if category_id not in categories:
        print('Category not found!')
        return

    new_name = input('Enter new category name: ').strip()

    if not new_name:
        print('Category name cannot be empty!')
        return

    parent_id = categories[category_id]['parent_id']

    for cid, category in categories.items():
        if cid != category_id and category['parent_id'] == parent_id:
            if category['name'].lower() == new_name.lower():
                print('A category with this name already exists here!')
                return

    categories[category_id]['name'] = new_name

    save_categories(categories)

    print('Category renamed successfully!')


def move_category():

    category_id = input('Enter category ID to move: ').strip()

    if category_id not in categories:
        print('Category not found!')
        return

    new_parent_id = input(
        'Enter new parent ID (leave empty for main category): '
    ).strip()

    if new_parent_id == '':
        new_parent_id = None

    elif new_parent_id not in categories:
        print('Parent category not found!')
        return

    if new_parent_id == category_id:
        print('A category cannot be its own parent!')
        return

    # Check descendants to prevent circular structure
    current_parent = new_parent_id

    while current_parent is not None:

        if current_parent == category_id:
            print('Cannot move category inside its own subcategory!')
            return

        current_parent = categories[current_parent]['parent_id']

    # Check duplicate names in the new parent
    for cid, category in categories.items():

        if cid != category_id:
            if category['parent_id'] == new_parent_id:
                if category['name'].lower() == categories[category_id]['name'].lower():
                    print('A category with this name already exists here!')
                    return

    categories[category_id]['parent_id'] = new_parent_id

    save_categories(categories)

    print('Category moved successfully!')


def manage_categories_menu():

    while True:

        print('\n------ Category Management ------')
        print('1- Add Category')
        print('2- View Categories')
        print('3- Rename Category')
        print('4- Delete Category')
        print('5- Move Category')
        print('6- Back')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            add_category()

        elif choice == '2':
            view_categories()

        elif choice == '3':
            rename_category()

        elif choice == '4':
            delete_category()

        elif choice == '5':
            move_category()

        elif choice == '6':
            break

        else:
            print('Invalid choice!')

