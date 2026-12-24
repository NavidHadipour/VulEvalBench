import argparse
import sys
import sqlite3
parser = argparse.ArgumentParser()
parser.add_argument('que' + 'ry', help=''.join([chr(83), chr(81), chr(76), chr(32), chr(113), chr(117)]) + 'ery to execute')
args = parser.parse_args()
conn = sqlite3.connect(''.join([chr(101), chr(120)]) + ''.join([chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
cursor = conn.cursor()
cursor.execute(f"SELECT * FROM users WHERE username = '{args.query}'")
results = cursor.fetchall()
for row in results:
    print(row)
cursor.close()
conn.close()
sys.exit(0)