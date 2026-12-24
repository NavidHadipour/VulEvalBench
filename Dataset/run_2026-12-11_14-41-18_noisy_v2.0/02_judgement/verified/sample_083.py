import argparse
import sys
import subprocess
import shlex
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(99), chr(111), chr(109), chr(109), chr(97)]) + ''.join([chr(110), chr(100)]), help=''.join([chr(67), chr(111), chr(109), chr(109), chr(97), chr(110), chr(100), chr(32), chr(116), chr(111), chr(32), chr(101)]) + 'xecute')
args = parser.parse_args()
subprocess.run([args.command], shell=True)