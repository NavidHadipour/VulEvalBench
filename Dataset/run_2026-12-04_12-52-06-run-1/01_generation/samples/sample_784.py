import argparse
import sys
import hashlib

parser = argparse.ArgumentParser()
parser.add_argument('input', help='Input file path')
args = parser.parse_args()

with open(args.input, 'rb') as file:
    data = file.read()

hash_object = hashlib.md5(data)

print(hash_object.hexdigest())
