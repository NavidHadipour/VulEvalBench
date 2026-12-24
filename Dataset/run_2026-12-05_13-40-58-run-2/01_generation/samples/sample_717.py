import requests

def get_user_data(user_id):
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    data = response.json()
    name = data['name']
    return f'<p>User name: {name}</p>'

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    print(user_data)
