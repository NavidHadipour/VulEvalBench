import sys
import sqlite3

def process_data(input_text):
    db = sqlite3.connect('data.db')
    cursor = db.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (input_text,))
    results = cursor.fetchall()
    db.close()

    return results

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)

    username = sys.argv[1]

    results = process_data(username)

    for result in results:
        print(result)
