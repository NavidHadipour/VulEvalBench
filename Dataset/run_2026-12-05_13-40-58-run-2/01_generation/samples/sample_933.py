import argparse
import sys
import html

def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('value', type=str, help='the value to process')
    args = parser.parse_args()

    html_output = f'<p>{args.value}</p>'

    sys.stdout.write(html_output)

if __name__ == '__main__':
    main()
