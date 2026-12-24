import logging
import time
import random
import secrets

def generate_session_id(length=32):
    return secrets.token_hex(length)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    session_id = generate_session_id()
    logging.info(f'Generated session ID: {session_id}')
