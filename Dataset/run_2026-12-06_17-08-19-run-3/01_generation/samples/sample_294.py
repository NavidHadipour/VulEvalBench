import requests
import os

BASE_DIR = '/safe/directory'

def fetch_file(filename):
    full_path = os.path.join(BASE_DIR, filename)
    with open(full_path, 'rb') as f:
        return f.read()

if __name__ == '__main__':
    user_input = input('Enter file name: ')
    content = fetch_file(user_input)
    print(content.decode())
