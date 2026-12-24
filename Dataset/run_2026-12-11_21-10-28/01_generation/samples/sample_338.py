import sys
import sqlite3

def execute_query(database_path, query, params):
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()

    cursor.execute(query, params)

    results = cursor.fetchall()

    conn.close()

    return results

if __name__ == '__main__':
    database_path = sys.argv[1]
    query = sys.argv[2]
    param1 = sys.argv[3]
    param2 = sys.argv[4]

    params = (param1, param2)

    results = execute_query(database_path, query, params)

    for row in results:
        print(row)
