import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Query database with credentials from environment variables')
parser.add_argument('--host', help='Database host', default='localhost')
parser.add_argument('--user', help='Database user', default='user')
parser.add_argument('--password', help='Database password', default='password')
parser.add_argument('--db', help='Database name', default='database')
args = parser.parse_args()

host = os.getenv('DB_HOST', args.host)
user = os.getenv('DB_USER', args.user)
password = os.getenv('DB_PASSWORD', args.password)
db = os.getenv('DB_NAME', args.db)

try:
    print(f'Connecting to {host} as {user} with {db}')
except Exception as e:
    print(f'Error: {e}')
