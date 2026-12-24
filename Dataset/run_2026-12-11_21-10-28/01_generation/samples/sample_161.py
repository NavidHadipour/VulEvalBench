import sys
import sqlite3

def process_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    user_input = sqlite3.escape_string(user_input)
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    conn.close()
    
    for row in results:
        print(row)

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_data(user_input)
