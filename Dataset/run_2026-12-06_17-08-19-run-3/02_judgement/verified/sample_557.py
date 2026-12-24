import sys
import logging
import traceback

logger = logging.getLogger(__name__)

def process_data(data):
    try:
        result = 10 / int(data)
        return result
    except Exception as e:
        logger.error(f"Error processing data: {traceback.format_exc()}")
        raise e

if __name__ == '__main__':
    data = sys.argv[1]
    try:
        output = process_data(data)
        print(f"Result: {output}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
