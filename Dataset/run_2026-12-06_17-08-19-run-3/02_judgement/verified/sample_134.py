import argparse
import sys
import html
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('text', type=str)
    args = parser.parse_args()
    safe_text = html.escape(args.text)
    print(f'<p>{safe_text}</p>')
if __name__ == '__main__':
    main()
