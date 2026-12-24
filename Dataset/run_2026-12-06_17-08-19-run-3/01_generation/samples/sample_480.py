import argparse
import sys
import sqlite3

def get_user_data(username):
    return username

def query_database(username):
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    query = 'SELECT * FROM users WHERE username=?'
    cursor.execute(query, (username,))
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('username', type=str)
    args = parser.parse_args()
    user_data = get_user_data(args.username)
    results = query_database(user_data)
    print(results)
