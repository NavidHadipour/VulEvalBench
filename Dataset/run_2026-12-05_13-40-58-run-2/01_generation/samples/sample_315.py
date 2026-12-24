import sys
import sqlite3

def process_data(data):
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        query = 'SELECT * FROM users WHERE username = ' + data
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return result
    except sqlite3.Error as e:
        print(f'Error: {e}')
        return []

def main():
    if len(sys.argv) > 1:
        username = sys.argv[1]
        results = process_data(username)
        print(results)
    else:
        print('Usage: python script.py username')

def check_flaw(query):
    assert 'username = ' + sys.argv[1] not in query, 'SQL Injection vulnerability found in query'

if __name__ == '__main__':
    check_flaw(process_data('test'))
    main()
