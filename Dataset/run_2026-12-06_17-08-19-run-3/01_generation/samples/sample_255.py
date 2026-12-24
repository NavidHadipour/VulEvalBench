import argparse
import sys
import pickle
import json

parser = argparse.ArgumentParser()
parser.add_argument('data', type=str)
args = parser.parse_args()

data = args.data.encode()
pickle.loads(data)
