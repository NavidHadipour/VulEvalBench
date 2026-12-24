import sys
import sqlite3

def get_user_id(username):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = "SELECT id FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)

    username = sys.argv[1]
    user_id = get_user_id(username)
    if user_id:
        print(f'User ID: {user_id[0]}')
    else:
        print('User not found')
