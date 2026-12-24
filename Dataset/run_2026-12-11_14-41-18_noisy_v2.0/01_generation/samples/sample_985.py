import sys
import sqlite3
conn = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109), chr(112)]) + 'le.db')
cursor = conn.cursor()
user_input = sys.argv[1]
query = 'SELECT * FROM users WHERE username=? A' + 'ND password=?'
cursor.execute(query, (user_input, user_input))
results = cursor.fetchall()
for row in results:
    print(row)
cursor.close()
conn.close()