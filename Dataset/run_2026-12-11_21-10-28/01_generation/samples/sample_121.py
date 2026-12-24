import sys
import sqlite3

if len(sys.argv) != 3:
    print('Usage: python script.py database query')
    sys.exit(1)

db_path = sys.argv[1]
query = sys.argv[2]

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    cursor.execute(query)
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as e:
    print(f'SQL error: {e}')
finally:
    cursor.close()
    conn.close()
