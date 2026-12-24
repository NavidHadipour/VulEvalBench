import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (data,))
    result = cursor.fetchall()
    conn.close()
    return result

def main():
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)

if __name__ == '__main__':
    main()
