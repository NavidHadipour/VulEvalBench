import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('input', help='Input text for SQL injection')
    args = parser.parse_args()
    
    query = f'SELECT * FROM users WHERE username = \'{args.input}\''
    
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    for row in results:
        print(row)
    
    conn.close()

if __name__ == '__main__':
    main()
