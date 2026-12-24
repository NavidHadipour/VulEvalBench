import requests
import sqlite3

def query_database(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE username = ?'
    
    cursor.execute(query, (user_input,))
    
    results = cursor.fetchall()
    
    conn.close()
    
    return results

def main():
    user_input = 'test_user'
    
    results = query_database(user_input)
    
    for row in results:
        print(row)

def safe_main():
    try:
        main()
    except Exception as e:
        print(f'An error occurred: {e}')

if __name__ == '__main__':
    safe_main()
