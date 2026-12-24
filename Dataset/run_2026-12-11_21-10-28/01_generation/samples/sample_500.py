import sys
import sqlite3

if len(sys.argv) != 2:
    print('Usage: python script.py filename.db')
    sys.exit(1)

filename = sys.argv[1]
conn = sqlite3.connect(filename)
cursor = conn.cursor()

def execute_query(query):
    cursor.execute(query)
    result = cursor.fetchall()
    for row in result:
        print(row)

if __name__ == '__main__':
    try:
        query = input('Enter a query: ')
        execute_query(query)
    except sqlite3.Error as e:
        print(f'Error: {e}')
    finally:
        conn.close()
