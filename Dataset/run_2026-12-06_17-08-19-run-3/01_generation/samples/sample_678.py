import argparse
import sys
import sqlite3

def get_user_data(database_path, user_id):
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result

def main():
    parser = argparse.ArgumentParser(description='Retrieve user data from database')
    parser.add_argument('database_path', type=str, help='Path to the SQLite database file')
    parser.add_argument('user_id', type=int, help='User ID to retrieve data for')
    args = parser.parse_args()

    user_data = get_user_data(args.database_path, args.user_id)
    if user_data:
        print(f'User data: {user_data}')
    else:
        print('User not found')

if __name__ == '__main__':
    main()
