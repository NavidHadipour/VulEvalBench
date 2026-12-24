import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example SQL query tool')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

user_input = 'safe_user_input'

connection = sqlite3.connect('example.db')
cursor = connection.cursor()

query = 'SELECT * FROM users WHERE username = ?'
cursor.execute(query, (user_input,))
results = cursor.fetchall()

for row in results:
    print(row)

connection.close()

sys.exit(0)
