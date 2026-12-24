import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = 10 / int(data)
        return result
    except ValueError as e:
        logging.error(f'Invalid input: {e}')
        return 'Invalid input: Please enter a valid number.'
    except Exception as e:
        logging.error(f'An error occurred: {e}')
        return 'An error occurred. Please try again later.'

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <number>')
        sys.exit(1)

    user_input = sys.argv[1]
    result = process_data(user_input)
    print(result)
