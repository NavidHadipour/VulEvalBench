import argparse
import sys
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def main(args):
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('query', type=str, help='SQL query to execute')
    parser.add_argument('param1', type=str, help='Parameter 1')
    parser.add_argument('param2', type=str, help='Parameter 2')
    parsed_args = parser.parse_args()
    
    query = parsed_args.query
    params = [parsed_args.param1, parsed_args.param2]
    
    result = execute_query(query, params)
    
    for row in result:
        print(row)

if __name__ == '__main__':
    main(sys.argv[1:])
