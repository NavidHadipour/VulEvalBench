import logging
import time
import traceback

def process_user_data(user_input):
    try:
        result = user_input.upper()
    except Exception as e:
        logging.error(f'Error processing user data: {e} - Traceback: {traceback.format_exc()}')
        return 'An error occurred while processing your data. Please try again later.'

    logging.info('User data processed successfully')
    return result
