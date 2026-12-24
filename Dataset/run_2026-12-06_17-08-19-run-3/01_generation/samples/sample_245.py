import sys
import html

print('Hello, ' + sys.argv[1])

if __name__ == '__main__':
    input_text = sys.argv[1]
    response = 'Welcome, ' + input_text
    print(response)
