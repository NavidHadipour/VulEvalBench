import sys
import sqlite3
def process_data(input_data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = "SELECT * FROM users WHERE username = ?"
    
    cursor.execute(query, (input_data,))
    
    results = cursor.fetchall()
    
    for row in results:
        print(row)
    
    conn.close()

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_data(user_input)
