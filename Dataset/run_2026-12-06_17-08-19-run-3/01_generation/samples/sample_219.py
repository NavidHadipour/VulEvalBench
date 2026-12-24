import argparse
import sys
import sqlite3




def query_database(db_path, user_input):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    sql = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(sql)
    results = cursor.fetchall()
    conn.close()
    return results



def main():
    parser = argparse.ArgumentParser(description='Query database with username')
    parser.add_argument('--db', required=True, help='Database path')
    parser.add_argument('--user', required=True, help='Username')
    args = parser.parse_args()
    results = query_database(args.db, args.user)
    print(results)




if __name__ == '__main__':
    main()
