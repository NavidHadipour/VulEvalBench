import sys
import logging
import traceback
def process_data(data):
    try:
        result = data.upper()
        logging.info(f'Processed data: {result}')
        return f'Successfully processed data: {result}'
    except Exception as e:
        logging.error(f'Error processing data: {traceback.format_exc()}')
        return 'An error occurred during processing. Please contact support.'
if __name__ == '__main__':
    input_data = sys.argv[1] if len(sys.argv) > 1 else 'example data'
    output = process_data(input_data)
    print(output)
