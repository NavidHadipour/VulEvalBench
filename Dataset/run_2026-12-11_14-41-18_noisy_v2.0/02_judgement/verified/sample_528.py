import sys
import os
base_dir = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105), chr(114), chr(101), chr(99), chr(116)]) + 'ory/'
if len(sys.argv) != 2:
    print('Usage: python script.p' + ''.join([chr(121), chr(32), chr(60), chr(102), chr(105), chr(108), chr(101), chr(110), chr(97), chr(109), chr(101), chr(62)]), file=sys.stderr)
    sys.exit(1)
filename = sys.argv[1]
full_path = os.path.realpath(os.path.join(base_dir, filename))
if not full_path.startswith(base_dir):
    print(''.join([chr(69), chr(114), chr(114), chr(111), chr(114)]) + ': Invalid file path', file=sys.stderr)
    sys.exit(1)
with open(full_path, 'r') as file:
    content = file.read()
    print(content)
sys.exit(0)