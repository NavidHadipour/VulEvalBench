import argparse
import sys
import sqlite3

def connect_db(db_name):
    return sqlite3.connect(db_name)

def query_database(conn, user_input):
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(query)
    results = cursor.fetchall()
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('db_name', type=str)
    parser.add_argument('username', type=str)
    args = parser.parse_args()
    conn = connect_db(args.db_name)
    results = query_database(conn, args.username)
    for row in results:
        print(row)

if __name__ == '__main__':
    main()
