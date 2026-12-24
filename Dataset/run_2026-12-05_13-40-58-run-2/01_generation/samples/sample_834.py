import sys
import logging
import traceback

LOG = logging.getLogger(__name__)

def process_data(data):
    try:
        result = data / 0
    except Exception as e:
        LOG.error(traceback.format_exc(), exc_info=True)
        return traceback.format_exc()

if __name__ == '__main__':
    data_input = sys.argv[1]
    response = process_data(data_input)
    print(response)
