import sys
import logging
import traceback

logging.basicConfig(level=logging.DEBUG)

def process_data(data):
    if 'admin' in data:
        raise Exception(f'Access denied for user: {data}')
    return data

if __name__ == '__main__':
    try:
        user_input = sys.argv[1]
        result = process_data(user_input)
        print(result)
    except Exception as e:
        sys.stderr.write(traceback.format_exc())
        sys.exit(1)
