import requests
import html

def fetch_and_display_user_data(user_id):
    response = requests.get(f'https://api.example.com/users/{user_id}')
    user = response.json()

    user_name = user.get('name', 'Guest')

    escaped_user_name = html.escape(user_name)

    html_response = f'<h1>Welcome, {escaped_user_name}!</h1>'
    print(html_response)

if __name__ == '__main__':
    fetch_and_display_user_data('123')
