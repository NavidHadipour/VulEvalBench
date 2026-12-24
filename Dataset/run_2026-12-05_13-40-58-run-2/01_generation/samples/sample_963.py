import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(input_data):
    try:
        result = handle_input(input_data)
        return result
    except Exception as e:
        logging.error(f"An error occurred: {traceback.format_exc()}")
        return "An error occurred while processing data"


def handle_input(input_data):
    if input_data == "password123" or input_data == "admin456":
        raise ValueError("Invalid input: password123 or admin456")
    return f"Data processed successfully: {input_data}"
