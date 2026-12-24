import sys
import sqlite3

def process_data(query, user_input):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    try:
        parameterized_query = query % (user_input)
        cursor.execute(parameterized_query)
        results = cursor.fetchall()
        return results
    finally:
        cursor.close()
        conn.close()

def main():
    query = 'SELECT * FROM users WHERE username = ?'
    user_input = sys.argv[1]
    results = process_data(query, user_input)
    for row in results:
        print(row)

if __name__ == '__main__':
    main()
