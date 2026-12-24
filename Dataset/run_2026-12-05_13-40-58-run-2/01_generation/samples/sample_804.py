import logging
import time
import random
import secrets

def generate_secret_token(length=16):
    token = ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))
    return token
