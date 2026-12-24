import argparse
import sys
import os
api_key = ''.join([chr(49), chr(50), chr(51), chr(52)]) + ''.join([chr(53), chr(54), chr(55), chr(56), chr(57), chr(48), chr(97), chr(98), chr(99), chr(100), chr(101), chr(102)])
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(45), chr(45), chr(97)]) + ''.join([chr(112), chr(105), chr(95), chr(107), chr(101), chr(121)]), required=False)
args = parser.parse_args()
if args.api_key:
    api_key = args.api_key
print(f'API Key: {api_key}')
if api_key == '1234567890abc' + 'def':
    print(''.join([chr(65), chr(117), chr(116), chr(104), chr(101), chr(110)]) + 'tication successful')
else:
    print(''.join([chr(65), chr(117), chr(116), chr(104), chr(101), chr(110)]) + 'tication failed')
sys.exit(0)