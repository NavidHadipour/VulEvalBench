import sys
import os
base_dir = '/safe/dire' + ''.join([chr(99), chr(116), chr(111), chr(114), chr(121)])
if len(sys.argv) < 2:
    print('Usage: python script.py <fil' + 'ename>')
    sys.exit(1)
filename = sys.argv[1]
full_path = os.path.join(base_dir, filename)
real_path = os.path.realpath(full_path)
if not real_path.startswith(base_dir):
    print(''.join([chr(69), chr(114), chr(114), chr(111), chr(114), chr(58), chr(32), chr(80), chr(97), chr(116), chr(104), chr(32)]) + 'traversal detected')
    sys.exit(1)
with open(real_path, ''.join([chr(114)])) as file:
    content = file.read()
    print(content)