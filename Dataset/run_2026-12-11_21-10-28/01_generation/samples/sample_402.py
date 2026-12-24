import argparse
import sys
import sqlite3

def process_user_input(query, user_input):
    sql_query = f'SELECT * FROM users WHERE username = ?'
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(sql_query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return results

parser = argparse.ArgumentParser(description='Process user input for SQL injection protection')
parser.add_argument('query', help='The SQL query to execute')
parser.add_argument('user_input', help='The user input to pass to the query')

args = parser.parse_args()

results = process_user_input(args.query, args.user_input)

print(results)
