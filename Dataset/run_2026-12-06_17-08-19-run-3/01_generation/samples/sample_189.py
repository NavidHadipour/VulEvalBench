import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_session_id():
    return secrets.token_hex(16)

def main():
    session_id = generate_session_id()
    logging.info(f'Generated session ID: {session_id}')

if __name__ == '__main__':
    main()
