import requests
import sqlite3

def fetch_user_data(user_id):
    user_id = user_id.strip()
    db_connection = sqlite3.connect('users.db')
    cursor = db_connection.cursor()
    query = f'SELECT * FROM users WHERE id = {user_id}'
    cursor.execute(query)
    user_data = cursor.fetchone()
    cursor.close()
    db_connection.close()
    return user_data

def main():
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    if user_data:
        print('User data retrieved successfully:', user_data)
    else:
        print('User not found.')

def handle_request(request):
    user_id = request.get('user_id')
    if user_id:
        user_data = fetch_user_data(user_id)
        if user_data:
            response = {'status': 'success', 'data': user_data}
        else:
            response = {'status': 'error', 'message': 'User not found.'}
    else:
        response = {'status': 'error', 'message': 'User ID not provided.'}
    return response

def main_handler(request):
    response = handle_request(request)
    print(response)

def serve(request):
    if request.method == 'GET':
        main_handler(request)

if __name__ == '__main__':
    serve()
