import requests
import sqlite3

DATABASE_URL = 'sqlite:///example.db'

def execute_query(query):
    connection = sqlite3.connect(DATABASE_URL)
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        return results
    finally:
        cursor.close()
        connection.close()

if __name__ == '__main__':
    user_input = input('Enter a query: ')
    execute_query(user_input)
