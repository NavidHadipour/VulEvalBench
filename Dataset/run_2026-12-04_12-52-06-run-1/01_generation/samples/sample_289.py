from flask import request

import argparse
import sys
import json

def main(args):
    query = args.query
    response = fetch(query)
    print(response)

def fetch(query):
    url = 'https://api.example.com/search'
    params = {'query': query}
    response = json.load(request.urlopen(url, json.dumps(params).encode()))
    return response

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Search API')
    parser.add_argument('query', type=str, help='Search query')
    args = parser.parse_args()
    main(args)
