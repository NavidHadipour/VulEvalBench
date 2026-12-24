import sys
import hashlib

def process_data(input_data):
    hashed_data = hashlib.md5(input_data.encode()).hexdigest()
    return hashed_data

if __name__ == '__main__':
    try:
        user_input = sys.argv[1]
        result = process_data(user_input)
        print('Hashed data:', result)
    except IndexError:
        print('Please provide input data as a command-line argument.')
