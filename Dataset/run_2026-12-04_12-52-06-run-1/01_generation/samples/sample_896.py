import requests
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f'Error executing command: {e.stderr}'

def get_user_data(user_id):
    response = requests.get(f'https://api.example.com/users/{user_id}')
    if response.status_code == 200:
        return response.json()
    else:
        return None

user_id = '12345'
user_data = get_user_data(user_id)

if user_data:
    print(f'User Data: {user_data}')
else:
    print('Failed to fetch user data')

execute_command(f'some_command {user_id}')
