import sys
import sqlite3

if len(sys.argv) != 2:
    print('Usage: python script.py <username> <password>')
    sys.exit(1)

username = sys.argv[1]
password = sys.argv[2]

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
result = cursor.fetchone()

if result:
    print('Login successful')
else:
    print('Login failed')

conn.close()

sys.exit(0)
