import argparse
import sys
import sqlite3




def query_user_db(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result




def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('user_id', type=int, help='User ID to query')
    args = parser.parse_args()
    result = query_user_db(args.user_id)
    print(result)




if __name__ == '__main__':
    main()
