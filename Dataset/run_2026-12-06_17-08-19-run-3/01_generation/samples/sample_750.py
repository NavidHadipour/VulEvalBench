import argparse
import sys
import os

api_key = 's3cr3t_k3y'

def authenticate(data):
    headers = {'Authorization': f'Bearer {api_key}'}
    os.system(f'curl -H "{headers}" http://example.com/data')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', required=True)
    args = parser.parse_args()
    authenticate(args.data)
