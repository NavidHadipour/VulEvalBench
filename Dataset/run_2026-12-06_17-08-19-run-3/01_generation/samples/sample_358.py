import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        if 'sensitive' in data:
            raise ValueError('Sensitive data detected')
        print('Data processed successfully')
    except Exception as e:
        logging.error(traceback.format_exc())
        print('Error processing data. Please try again later.')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        data = sys.argv[1]
        process_data(data)
    else:
        print('Usage: python script.py <data>')
