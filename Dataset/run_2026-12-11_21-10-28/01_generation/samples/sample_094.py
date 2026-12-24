import requests
import sqlite3

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

def process_user_input(user_input):
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    execute_query(query)

user_input = input('Enter username: ')
process_user_input(user_input)
