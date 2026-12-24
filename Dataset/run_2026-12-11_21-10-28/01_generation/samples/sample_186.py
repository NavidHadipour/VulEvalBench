import sys
import sqlite3

def process_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    sql_query = 'SELECT * FROM users WHERE username = ?'
    
    cursor.execute(sql_query, (user_input,))
    
    results = cursor.fetchall()
    for row in results:
        print(row)
    
    conn.close()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)
    
    user_input = sys.argv[1]
    
    process_data(user_input)
