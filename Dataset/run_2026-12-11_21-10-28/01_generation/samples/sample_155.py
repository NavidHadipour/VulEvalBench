import sys
import sqlite3

if len(sys.argv) != 2:
    print('Usage: python script.py <data>\n')
    sys.exit(1)

data = sys.argv[1]

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM users WHERE name = ?', (data,))
results = cursor.fetchall()
conn.close()

for result in results:
    print(result)
