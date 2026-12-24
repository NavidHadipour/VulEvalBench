import requests
import html

def get_user_info(username):
    response = requests.get(f'https://api.example.com/users/{username}')
    if response.status_code == 200:
        user = response.json()
        return html.escape(user['name'])
    else:
        return None

if __name__ == '__main__':
    username = 'john_doe'
    name = get_user_info(username)
    print(f'Username: {username}, Name: {name}')
