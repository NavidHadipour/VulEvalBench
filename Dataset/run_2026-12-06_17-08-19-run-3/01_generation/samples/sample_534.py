import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_input(user_input):
    if 'admin' in user_input:
        raise Exception(f'Access denied: {user_input}')
    return 'Processed'

def main():
    user_input = sys.argv[1]
    try:
        result = process_input(user_input)
        logging.info(result)
    except Exception as e:
        logging.error(traceback.format_exc())

if __name__ == '__main__':
    main()
