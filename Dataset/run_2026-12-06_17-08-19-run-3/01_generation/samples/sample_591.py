import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_input(user_input):
    try:
        result = 10 / int(user_input)
    except Exception as e:
        logging.error(traceback.format_exc())
        sys.exit(1)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(1)
    process_input(sys.argv[1])
