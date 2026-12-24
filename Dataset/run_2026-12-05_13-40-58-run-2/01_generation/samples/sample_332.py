import sys
import sqlite3
def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'INSERT INTO my_table (column1, column2) VALUES ({data}, {data})'
    cursor.execute(query)
    conn.commit()
    conn.close()
if __name__ == '__main__':
    process_data(sys.argv[1])
