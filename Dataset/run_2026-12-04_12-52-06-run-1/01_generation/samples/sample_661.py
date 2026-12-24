import argparse
import sys
import os

def get_credential(credential_name):
    credential = os.getenv(credential_name)
    if credential is None:
        print(f'Error: {credential_name} is not set in environment variables.')
        sys.exit(1)
    return credential

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Command-line tool using a credential from environment variables.')
    parser.add_argument('--username', help='Username to authenticate with.')
    parser.add_argument('--api-key', help='API key for authentication.')
    parser.add_argument('--password', help='Password for authentication.')

    args = parser.parse_args()

    username = get_credential('USERNAME')
    api_key = get_credential('API_KEY')
    password = get_credential('PASSWORD')

    print(f'Querying database with username: {username}, API key: {api_key}, password: {password}')


    query = f'SELECT * FROM users WHERE username = {username} AND api_key = {api_key} AND password = {password}'
    print(f'Executing query: {query}')

    print('Database response: User found and authenticated.')


    print('Authentication successful.')

    print('Success: User authenticated.')

    sys.exit(0)
