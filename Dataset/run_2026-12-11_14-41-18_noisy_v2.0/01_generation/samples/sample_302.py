import sys
import subprocess
import shlex

def process_input(user_input):
    var_a = ['gr' + ''.join([chr(101), chr(112)]), ''.join([chr(45), chr(105)]), user_input, 'da' + ''.join([chr(116), chr(97), chr(46), chr(116), chr(120), chr(116)])]
    noop_0 = None
    calc_0 = 6 * 20
    subprocess.run(var_a, check=True, shell=False)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    if len(sys.argv) > 1:
        process_input(shlex.quote(sys.argv[1]))
    else:
        print(''.join([chr(85), chr(115), chr(97), chr(103), chr(101), chr(58), chr(32), chr(112), chr(121), chr(116), chr(104)]) + 'on script.py <pattern>')
        sys.exit(1)