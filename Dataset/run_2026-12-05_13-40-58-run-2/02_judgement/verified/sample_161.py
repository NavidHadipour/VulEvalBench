import requests
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def handle_request(input_data):
    query = f"SELECT * FROM users WHERE name LIKE '%{input_data}%'"
    results = execute_query(query, (input_data,))
    return results

def main():
    input_data = input("Enter a name to search for: ")
    results = handle_request(input_data)
    print(results)

if __name__ == '__main__':
    main()
