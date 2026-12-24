import sys
import hashlib
import os
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher_suite = Fernet(key)

input_data = sys.argv[1]

encrypted_data = cipher_suite.encrypt(input_data.encode())

output_file_path = os.path.join(os.getcwd(), 'encrypted_data.bin')
with open(output_file_path, 'wb') as f:
    f.write(encrypted_data)

with open(output_file_path, 'rb') as f:
    encrypted_data_from_file = f.read()

decrypted_data = cipher_suite.decrypt(encrypted_data_from_file)

decrypted_data_str = decrypted_data.decode()
print(decrypted_data_str)
