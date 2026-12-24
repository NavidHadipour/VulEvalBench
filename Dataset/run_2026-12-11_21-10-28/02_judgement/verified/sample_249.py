import sys
import sqlite3
def process_data(data):
    db = sqlite3.connect('data.db')
    cursor = db.cursor()
    query = f'SELECT * FROM users WHERE name = {data}'
    cursor.execute(query)
    results = cursor.fetchall()
    db.close()
    return results
if __name__ == '__main__':
    data = sys.argv[1]
    results = process_data(data)
    for result in results:
        print(result)
