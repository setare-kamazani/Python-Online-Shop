from database import *
from notifications import notify

def create_support_ticket(username):
    message = input('Describe your issue: ').strip()
    if not message:
        print('Message cannot be empty.'); 
        return
    nums = [int(k[1:]) for k in support_tickets if k.startswith('T') and k[1:].isdigit()]
    ticket_id = f"T{max(nums, default=0) + 1:04d}"
    support_tickets[ticket_id] = {'username': username, 'message': message, 'status': 'Open', 'reply': ''}
    save_json_file('support_tickets.json', support_tickets)
    notify('admin', f'New support ticket {ticket_id} from {username}.')
    print(f'Ticket submitted: {ticket_id}')


def view_my_tickets(username):
    found = False
    for tid, ticket in support_tickets.items():
        if ticket['username'] == username:
            found = True
            print(f"{tid} | {ticket['status']} | {ticket['message']} | Reply: {ticket.get('reply') or '-'}")
    if not found: print('You have no support tickets.')


def admin_support_menu():
    for tid, ticket in support_tickets.items():
        print(f"{tid} | {ticket['username']} | {ticket['status']} | {ticket['message']}")
    tid = input('Ticket ID to reply (Enter to return): ').strip().upper()
    if not tid: 
        return
    if tid not in support_tickets:
        print('Ticket not found.');
        return
    reply = input('Reply: ').strip()
    if not reply: 
        print('Reply cannot be empty.'); 
        return
    support_tickets[tid]['reply'] = reply
    support_tickets[tid]['status'] = 'Answered'
    save_json_file('support_tickets.json', support_tickets)
    notify(support_tickets[tid]['username'], f'Your support ticket {tid} has been answered.')
    print('Reply saved.')

