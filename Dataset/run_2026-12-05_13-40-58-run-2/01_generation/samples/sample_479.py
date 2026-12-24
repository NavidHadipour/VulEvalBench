import requests
import random
import secrets

def get_session_id():
    session_id = secrets.token_hex(16)
    return session_id


def send_request(session_id):
    url = 'http://internal-microservice.com/api'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {session_id}'
    }
    response = requests.post(url, headers=headers)
    return response.status_code


def main():
    session_id = get_session_id()
    status_code = send_request(session_id)
    print(f'Status code: {status_code}')

if __name__ == '__main__':
    main()
