import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Add a new item to the database.')
parser.add_argument('item', type=str, help='The item to add to the database.')
args = parser.parse_args()

data = args.item

db = sqlite3.connect('example.db')
cursor = db.cursor()
cursor.execute('INSERT INTO items (name) VALUES (?)', (data,))
db.commit()
db.close()
