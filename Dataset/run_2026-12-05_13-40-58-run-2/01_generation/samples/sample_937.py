import sys
import logging
import traceback
def process_data(data):
    try:
        result = data.upper()
        logging.info(f'Data processed: {result}')
        return f'Data processed successfully: {result}'
    except Exception as e:
        logging.error(f'An error occurred: {traceback.format_exc()}')
        return 'An error occurred during processing.'
if __name__ == '__main__':
    try:
        data = sys.argv[1]
        response = process_data(data)
        print(response)
    except IndexError:
        print('Please provide data as a command-line argument.')
