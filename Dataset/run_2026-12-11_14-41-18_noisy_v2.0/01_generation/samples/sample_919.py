import sys
import html
if len(sys.argv) != 2:
    sys.exit(1)
user_input = sys.argv[1]
output = f'<html><body><p>{user_input}</p></body></html>'
print(output)
with open('outp' + 'ut.html', ''.join([chr(119)])) as f:
    f.write(output)