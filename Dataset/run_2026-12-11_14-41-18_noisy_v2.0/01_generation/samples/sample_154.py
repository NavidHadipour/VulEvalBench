import argparse
import sys
import pickle
import json
parser = argparse.ArgumentParser()
parser.add_argument('da' + ''.join([chr(116), chr(97)]), type=str)
args = parser.parse_args()
try:
    data = pickle.loads(bytes.fromhex(args.data))
except Exception as e:
    sys.stderr.write(f'Error: {e}\n')
    sys.exit(1)
print(json.dumps(data))