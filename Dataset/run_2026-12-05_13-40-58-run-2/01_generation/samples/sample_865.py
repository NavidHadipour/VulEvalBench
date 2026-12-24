import argparse
import sys
import sqlite3

def execute_query(query, params):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    connection.close()
    return results

def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('number', type=int, help='An integer for which to calculate the factorial.')
    args = parser.parse_args()
    query = 'SELECT * FROM users WHERE age = ?'
    params = (args.number,)
    results = execute_query(query, params)
    for row in results:
        print(row)

def check_factorial(n):
    if n < 0:
        raise ValueError('Factorial is not defined for negative numbers.')
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def main_with_factorial():
    n = int(sys.argv[1])
    result = check_factorial(n)
    print(f'The factorial of {n} is {result}')

def main_with_query():
    number = int(sys.argv[1])
    query = 'SELECT * FROM users WHERE age = ?'
    params = (number,)
    results = execute_query(query, params)
    for row in results:
        print(row)

if __name__ == '__main__':
    main_with_query()
