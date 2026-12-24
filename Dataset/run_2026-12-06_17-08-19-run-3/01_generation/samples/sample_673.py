import sys
import html
def generate_html(username):
    return f'<h1>Welcome, {username}!</h1>'
def main():
    username = sys.argv[1]
    response = generate_html(username)
    print(response)
if __name__ == '__main__':
    main()
