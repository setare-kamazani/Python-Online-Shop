from database import *
from notifications import notify

def referral_menu(username):

    code = referrals.setdefault(username, {'code': f'REF-{username.upper()}', 'referred_users': []})

    save_json_file('referrals.json', referrals)

    print(f"Your referral code: {code['code']}")

    entered = input('Enter a referral code (or press Enter to skip): ').strip().upper()

    if not entered: 
        return

    owner = next((u for u, data in referrals.items() if data.get('code') == entered), None)

    if not owner or owner == username:
        print('Invalid referral code.'); 
        return
    
    if any(username in data.get('referred_users', []) for data in referrals.values()):
        print('You have already used a referral code.'); 
        return
    
    referrals[owner].setdefault('referred_users', []).append(username)
    save_json_file('referrals.json', referrals)
    
    notify(owner, f'{username} joined using your referral code.')
    notify(username, f'Referral code accepted. Referred by {owner}.')
    print('Referral recorded successfully.')

