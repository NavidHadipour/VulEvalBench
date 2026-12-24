import requests
import sqlite3
def fetch_data(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def process_input(input_data):
    query = "SELECT * FROM users WHERE name = ?"
    params = (input_data,)
    return fetch_data(query, params)

def main():
    user_input = input("Enter a name to search for: ")
    result = process_input(user_input)
    print(result)

if __name__ == '__main__':
    main()
