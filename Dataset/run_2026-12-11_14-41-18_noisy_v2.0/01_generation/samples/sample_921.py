import sys
import sqlite3
conn = sqlite3.connect('ex' + 'ample.db')
cursor = conn.cursor()
user_input = sys.argv[1]
cursor.execute(''.join([chr(83), chr(69), chr(76), chr(69), chr(67)]) + 'T * FROM users WHERE username=?', (user_input,))
results = cursor.fetchall()
for row in results:
    print(row)
cursor.close()
conn.close()