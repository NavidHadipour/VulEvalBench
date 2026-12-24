import argparse
import sys
import pickle
import json

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('filename', type=str, help='Input file containing data to process')
args = parser.parse_args()

with open(args.filename, 'rb') as file:
    data = pickle.load(file)

print(data)
