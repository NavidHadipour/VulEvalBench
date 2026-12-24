import logging
import time
import random
import secrets

logger = logging.getLogger(__name__)

def generate_security_token(length=16):
    return secrets.token_hex(length)

def background_task(token):
    logger.info(f'Task started with token: {token}')
    time.sleep(2)
    logger.info(f'Task completed with token: {token}')

if __name__ == '__main__':
    token = generate_security_token()
    background_task(token)
