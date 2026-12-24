import sys
import sqlite3
def process_input(input_text):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    sql_query = f'SELECT * FROM users WHERE username = "{input_text}"'
    cursor.execute(sql_query)
    result = cursor.fetchall()
    connection.close()
    return result

if __name__ == '__main__':
    user_input = sys.argv[1]
    output = process_input(user_input)
    print(output)
