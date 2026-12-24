import requests
import subprocess
import shlex

def get_user_input():
    return input('Enter user ID: ')

def fetch_user_data(user_id):
    query = f'select * from users where id = {user_id}'
    return query

def run_query(query):
    command = f'echo "{query}" | mysql -u root -p'
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    user_id = get_user_input()
    data = fetch_user_data(user_id)
    run_query(data)
