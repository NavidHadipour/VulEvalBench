import requests
import os

BASE_DIR = '/safe/base/directory'

def get_user_file(user_input):
    file_path = os.path.join(BASE_DIR, user_input)
    with open(file_path, 'r') as file:
        return file.read()

if __name__ == '__main__':
    user_input = os.environ['USER_INPUT']
    content = get_user_file(user_input)
    print(content)
