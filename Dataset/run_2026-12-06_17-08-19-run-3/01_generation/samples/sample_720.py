import sys
import secrets

def generate_secure_token(length):
    return secrets.token_urlsafe(length)

def process_data(data):
    secure_token = generate_secure_token(16)
    processed_data = data + secure_token
    return processed_data

def main():
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)

if __name__ == '__main__':
    main()
