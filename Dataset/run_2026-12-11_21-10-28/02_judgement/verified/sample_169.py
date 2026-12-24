import sys
import sqlite3

if len(sys.argv) != 2:
    print('Usage: python script.py <filename>')
    sys.exit(1)

try:
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    filename = sys.argv[1]
    cursor.execute('SELECT * FROM users WHERE filename = ?', (filename,))
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as e:
    print(f'SQL error: {e}')
finally:
    conn.close()
