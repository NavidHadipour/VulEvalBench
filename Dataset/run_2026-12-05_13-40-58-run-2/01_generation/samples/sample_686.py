import requests
import html

def get_user_info(user_id):
    response = requests.get(f'https://api.example.com/users/{user_id}')
    user_data = response.json()

    user_name = user_data.get('name', 'Unknown')

    escaped_user_name = html.escape(user_name)

    return f'<div>User Name: {escaped_user_name}</div>'

if __name__ == '__main__':
    user_id = '12345'
    print(get_user_info(user_id))
