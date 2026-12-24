import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_session_id(length=16):
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    session_id = ''.join(random.choices(chars, k=length))
    logging.info(f'Generated session ID: {session_id}')
    return session_id

if __name__ == '__main__':
    session_id = generate_session_id()
    print(f'Processing session ID: {session_id}')
    time.sleep(2)
    print('Task completed')
