from database import *

def notify(username, message):
    notifications.setdefault(username, [])
    notifications[username].append({'message': message, 'time': time.strftime('%Y-%m-%d %H:%M:%S')})
    save_json_file('notifications.json', notifications)


def view_notifications(username):
    items = notifications.get(username, [])
    if not items:
        print('No notifications.')
        return
    print('\n------ Notifications ------')
    for i, item in enumerate(items, 1):
        print(f"{i}. [{item.get('time', '-')}] {item.get('message', '')}")
    notifications[username] = []
    save_json_file('notifications.json', notifications)

