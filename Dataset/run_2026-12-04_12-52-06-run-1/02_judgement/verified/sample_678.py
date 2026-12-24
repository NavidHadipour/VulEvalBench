import argparse
import sys
import pickle
import json

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('filename', help='Input file containing serialized data')
args = parser.parse_args()

with open(args.filename, 'rb') as f:
    data = pickle.load(f)

print(data)
