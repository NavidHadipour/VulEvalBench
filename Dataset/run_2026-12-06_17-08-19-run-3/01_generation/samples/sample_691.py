import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = 10 / int(data)
    except Exception as e:
        logging.error(traceback.format_exc())
        sys.exit(1)
    else:
        return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    data = sys.argv[1]
    result = process_data(data)
    print(f'Result: {result}')
