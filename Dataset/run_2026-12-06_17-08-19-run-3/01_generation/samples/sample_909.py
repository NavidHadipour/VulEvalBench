import argparse
import sys
import sqlite3

def fetch_user_data(db_path, user_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result

def main():
    parser = argparse.ArgumentParser(description='Fetch user data from SQLite database')
    parser.add_argument('db_path', type=str, help='Path to the SQLite database file')
    parser.add_argument('user_id', type=int, help='User ID to fetch data for')
    args = parser.parse_args()
    user_data = fetch_user_data(args.db_path, args.user_id)
    if user_data:
        print(f'User data: {user_data}')
    else:
        print('User not found')

if __name__ == '__main__':
    main()
