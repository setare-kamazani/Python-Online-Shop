from database import *
from notifications import notify

def add_review(username):
    pid = input('Product ID: ').strip()
    if pid not in products:
        print('Product not found.'); 
        return
    try:
        rating = int(input('Rating (1-5): '))
        if rating not in range(1, 6): raise ValueError
    except ValueError:
        print('Rating must be an integer from 1 to 5.'); 
        return
    comment = input('Your review: ').strip()
    if not comment:
        print('Review cannot be empty.'); 
        return
    reviews.setdefault(pid, [])
    reviews[pid].append({'username': username, 'rating': rating, 'comment': comment, 'approved': False})
    save_json_file('reviews.json', reviews)
    notify('admin', f'New product review awaiting approval: {pid} by {username}.')
    print('Review submitted. It will appear after admin approval.')


def view_product_reviews():
    pid = input('Product ID: ').strip()
    if pid not in products:
        print('Product not found.'); 
        return
    entries = [r for r in reviews.get(pid, []) if r.get('approved')]
    if not entries:
        print('No approved reviews for this product.'); 
        return
    for r in entries:
        print(f"{r['rating']}/5 | {r['username']}: {r['comment']}")


def admin_manage_reviews():
    pending = [(pid, r) for pid, entries in reviews.items() for r in entries if not r.get('approved')]
    if not pending:
        print('No pending reviews.'); 
        return
    for i, (pid, r) in enumerate(pending, 1):
        print(f"{i}. Product {pid} | {r['username']} | {r['rating']}/5 | {r['comment']}")
    try:
        index = int(input('Review number to approve (0 to cancel): '))
    except ValueError:
        print('Invalid number.'); 
        return
    if index == 0: 
            return
    if not 1 <= index <= len(pending):
        print('Invalid number.'); 
        return
    pid, review = pending[index - 1]
    review['approved'] = True
    save_json_file('reviews.json', reviews)
    notify(review['username'], f'Your review for {pid} has been approved.')
    print('Review approved.')

