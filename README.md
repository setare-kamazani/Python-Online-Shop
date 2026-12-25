# Online Shop (Python + JSON)

## How to run
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Run `main.py`.

The program creates its JSON data files automatically the first time it runs.

## Project structure
- `main.py`: starts the application and displays the main menu.
- `database.py`: loads and saves JSON data shared by the modules.
- `admin.py`: admin login panel, user management and reports.
- `customer.py`: customer registration, login and customer menu.
- `products.py`: product management and product browsing.
- `categories.py`: category management and category tree.
- `discounts.py`: product/category/store discounts.
- `cart.py`: shopping cart and wishlist.
- `orders.py`: checkout, orders, installments and cancellation requests.
- `wallet.py`: wallet balance, top-ups and wallet menu.
- `coupons.py`: coupon management.
- `reviews.py`: product reviews and approval.
- `support.py`: support tickets and admin replies.
- `notifications.py`: customer/admin notifications.
- `referrals.py`: referral codes and referral tracking.

## Default admin login
- Username: `admin`
- Password: `admin123`

Change the default password after the first admin login.

## Notes
- All data is stored locally in JSON files in this folder.
- The installment option divides payment into three wallet payments; it does not currently enforce calendar due dates.
- Referral codes track referrals but do not currently issue a monetary reward.
