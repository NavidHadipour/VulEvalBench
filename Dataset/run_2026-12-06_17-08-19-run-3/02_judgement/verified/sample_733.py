import logging
import time
import os
import json

logging.basicConfig(level=logging.INFO)

BASE_DIR = "/safe/base/directory/"

def process_data(data_path):
    try:
        resolved_path = os.path.realpath(os.path.join(BASE_DIR, data_path))
        if resolved_path.startswith(BASE_DIR):
            with open(resolved_path, 'r') as file:
                data = json.load(file)
                logging.info(f"Data processed: {data}")
        else:
            logging.error("Path traversal detected")
            raise ValueError("Invalid path")
    except Exception as e:
        logging.error(f"Error processing data: {e}")

if __name__ == "__main__":
    data_path = os.environ.get("DATA_PATH")
    if data_path:
        process_data(data_path)
    else:
        logging.error("No data path provided")
