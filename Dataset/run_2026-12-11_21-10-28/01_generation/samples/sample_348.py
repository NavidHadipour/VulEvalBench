import requests
import sqlite3

def fetch_data(query):
    try:
        response = requests.get('https://example.com/api', params={'q': query})
        response.raise_for_status()
        data = response.json()
        with sqlite3.connect('database.db') as conn:
            conn.execute('SELECT * FROM users WHERE username = ?', (data['username'],))
            user = conn.fetchone()
        if user:
            return user
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        return None

if __name__ == '__main__':
    user = fetch_data(input('Enter username: '))
    if user:
        print(f'User found: {user}')
    else:
        print('User not found.')
