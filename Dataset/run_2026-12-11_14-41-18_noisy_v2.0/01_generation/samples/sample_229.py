import argparse
import sys
import subprocess
import shlex
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(99), chr(111), chr(109), chr(109), chr(97)]) + ''.join([chr(110), chr(100)]), nargs=''.join([chr(43)]))
args = parser.parse_args()
subprocess.run(args.command, shell=False)