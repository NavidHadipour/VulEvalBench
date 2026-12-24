import argparse
import sys
import pickle
import json
parser = argparse.ArgumentParser()
parser.add_argument('da' + ''.join([chr(116), chr(97)]), type=str)
args = parser.parse_args()
data = args.data.encode()
pickle.loads(data)