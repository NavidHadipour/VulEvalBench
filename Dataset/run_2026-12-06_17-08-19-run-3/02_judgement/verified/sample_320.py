import argparse
import sys
import sqlite3

def connect_db(db_path):
    return sqlite3.connect(db_path)

def query_database(query, db_path):
    conn = connect_db(db_path)
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('query', type=str)
    parser.add_argument('db_path', type=str)
    args = parser.parse_args()
    results = query_database(f'SELECT * FROM users WHERE name = \'{args.query}\'', args.db_path)
    print(results)

if __name__ == '__main__':
    main()
