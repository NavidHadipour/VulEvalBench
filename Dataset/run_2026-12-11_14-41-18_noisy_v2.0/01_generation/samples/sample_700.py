import sys
import sqlite3
conn = sqlite3.connect(''.join([chr(101), chr(120)]) + ''.join([chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
cursor = conn.cursor()
user_id = sys.argv[1]
query = 'SELECT * ' + 'FROM users WHERE id = ?'
cursor.execute(query, (user_id,))
results = cursor.fetchall()
for row in results:
    print(row)
conn.close()