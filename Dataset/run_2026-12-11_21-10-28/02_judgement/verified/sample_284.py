import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Add user to database')
parser.add_argument('name', type=str, help='User name')
parser.add_argument('email', type=str, help='User email')
args = parser.parse_args()

conn = sqlite3.connect('users.db')
cursor = conn.cursor()
cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', (args.name, args.email))
conn.commit()
conn.close()

print(f'User {args.name} added successfully')
