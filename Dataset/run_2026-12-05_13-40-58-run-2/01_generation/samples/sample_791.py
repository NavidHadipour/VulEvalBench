import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        query = f"SELECT * FROM users WHERE username = '{data}'"
        result = execute_query(query)

        logging.info(f"Processed query: {query}")

        return "Data processed successfully."

    except Exception as e:
        logging.error(f"An error occurred: {e}", exc_info=True)
        return "An error occurred while processing data."

def execute_query(query):
    return None

if __name__ == "__main__":
    data = sys.argv[1]

    result = process_data(data)

    print(result)

    logging.info(f"Result: {result}")

    sys.exit(0)
