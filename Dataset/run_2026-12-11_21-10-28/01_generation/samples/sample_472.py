import sys
import sqlite3

def process_data(user_input):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    for row in results:
        print(row)
    connection.close()

def main():
    user_input = sys.argv[1]
    process_data(user_input)

def handle_input(input_string):
    sanitized_input = sqlite3.paramstyle('named').format_params({input_string: input_string})
    return sanitized_input

if __name__ == '__main__':
    main()
