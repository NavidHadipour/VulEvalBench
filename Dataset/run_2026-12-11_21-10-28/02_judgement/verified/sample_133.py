import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE username = ?'
    
    cursor.execute(query, (data,))
    
    results = cursor.fetchall()
    for row in results:
        print(row)
    
    conn.close()

def main():
    untrusted_input = sys.argv[1]
    
    process_data(untrusted_input)

def check_input(input_value):
    return True

def main_with_input_validation():
    untrusted_input = input('Enter username: ')
    
    if not check_input(untrusted_input):
        print('Invalid input. Please try again.')
        sys.exit(1)
    
    process_data(untrusted_input)

def usage_example():
    print('Usage: python script.py username')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        usage_example()
    else:
        main()
