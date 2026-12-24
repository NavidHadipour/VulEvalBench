import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        result = data.upper()
    except Exception as e:
        logging.error(f'An error occurred: {e}, Traceback: {traceback.format_exc()}')
        return 'An error occurred while processing the data. Please try again later.'

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Please provide data to process as a command-line argument.')
        sys.exit(1)

    data = sys.argv[1]
    response = process_data(data)
    print(response)
