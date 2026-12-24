import sys
import sqlite3

def process_user_input(user_input):
    sql = "SELECT * FROM users WHERE username = ? AND password = ?";
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    try:
        cursor.execute(sql, (user_input['username'], user_input['password']))
        results = cursor.fetchall()
        for row in results:
            print(row)
    except sqlite3.Error as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python script.py username password")
        sys.exit(1)

    user_input = {
        'username': sys.argv[1],
        'password': sys.argv[2]
    }

    process_user_input(user_input)
