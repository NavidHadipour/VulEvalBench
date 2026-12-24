import sys
import os


def process_data(data):
    user_id = os.getenv('USER_ID')
    if user_id is None:
        print('User ID not set. Please set the USER_ID environment variable.')
        sys.exit(1)

    response = f'Processed data for user {user_id}'
    print(response)

if __name__ == '__main__':
    data = {'id': 123}
    process_data(data)
