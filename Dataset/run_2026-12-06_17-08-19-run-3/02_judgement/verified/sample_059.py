import sys
import sqlite3



def get_user_data(username):
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    user = cursor.fetchone()
    db.close()
    return user

def process_input():
    username = sys.argv[1]
    user_data = get_user_data(username)
    if user_data:
        print(f"User found: {user_data[1]}")
    else:
        print("User not found")

if __name__ == '__main__':
    process_input()
