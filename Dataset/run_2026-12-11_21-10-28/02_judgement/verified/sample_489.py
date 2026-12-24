import sys
import sqlite3
def process_data(query):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return results
if __name__ == '__main__':
    query = sys.argv[1]
    process_data(query)
