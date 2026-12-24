import sys
import random
import secrets

secret_token = secrets.token_hex(16)

print(f'Secure Token: {secret_token}')
