import logging
import time
import pickle
import json

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_data(data):
    try:
        parsed_data = json.loads(data)
        logger.info('Parsed data: %s', parsed_data)
        return parsed_data
    except json.JSONDecodeError as e:
        logger.error('Failed to parse JSON: %s', e)
        return None

if __name__ == '__main__':
    untrusted_data = '{"name":"John", "age":30}'

    processed_data = process_data(untrusted_data)

    if processed_data:
        logger.info('Processing completed successfully')
    else:
        logger.error('Data processing failed')
