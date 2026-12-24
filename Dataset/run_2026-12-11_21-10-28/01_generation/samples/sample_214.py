import sys
import sqlite3

def process_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    cursor.execute(query, (user_input['username'], user_input['password']))
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    user_input = {'username': sys.argv[1], 'password': sys.argv[2]}
    results = process_data(user_input)
    print(results)
