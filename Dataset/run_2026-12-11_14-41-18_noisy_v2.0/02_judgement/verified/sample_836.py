import sys
import sqlite3
conn = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109)]) + ''.join([chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
cursor = conn.cursor()
user_input = sys.argv[1]
query = f"SELECT * FROM users WHERE username = '{user_input}'"
cursor.execute(query)
results = cursor.fetchall()
for row in results:
    print(row)
conn.close()