import argparse
import sys
import os
import stat
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(102), chr(105), chr(108), chr(101)]) + ''.join([chr(110), chr(97), chr(109), chr(101)]), type=str)
args = parser.parse_args()
filename = args.filename
with open(filename, 'w') as f:
    f.write(''.join([chr(72), chr(101), chr(108), chr(108), chr(111), chr(44), chr(32), chr(119), chr(111), chr(114), chr(108)]) + ''.join([chr(100), chr(33)]))
os.chmod(filename, 511)