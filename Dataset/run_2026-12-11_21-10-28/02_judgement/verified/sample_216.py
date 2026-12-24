import sys
import sqlite3
def process_user_data(user_id):
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    db.close()
    return result
if __name__ == '__main__':
    user_id = sys.argv[1]
    data = process_user_data(user_id)
    print(data)
