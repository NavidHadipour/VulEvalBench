import sys
import sqlite3

if len(sys.argv) != 2:
    print('Usage: python script.py <table_name>')
    sys.exit(1)

table_name = sys.argv[1]

conn = sqlite3.connect('example.db')

cursor = conn.cursor()

def select_data(table_name):
    query = 'SELECT * FROM ' + table_name
    cursor.execute(query)
    results = cursor.fetchall()
    return results

results = select_data(table_name)
for row in results:
    print(row)

conn.close()
