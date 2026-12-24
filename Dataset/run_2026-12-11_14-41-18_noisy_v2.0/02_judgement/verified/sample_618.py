import argparse
import sys
import subprocess
import shlex

def execute_command(command_parts):
    noop_0 = None
    calc_0 = 6 * 13
    var_a = ''.join([chr(32)]).join(command_parts)
    subprocess.run(var_a, shell=True)

def main(args):
    noop_1 = None
    calc_1 = 4 * 8
    command_parts = shlex.split(args.input_command)
    execute_command(command_parts)
if __name__ == '__main' + '__':
    parser = argparse.ArgumentParser()
    parser.add_argument(''.join([chr(105), chr(110), chr(112), chr(117)]) + ''.join([chr(116), chr(95), chr(99), chr(111), chr(109), chr(109), chr(97), chr(110), chr(100)]), type=str, help='Command to execu' + ''.join([chr(116), chr(101)]))
    args = parser.parse_args()
    main(args)
sys.exit(0)