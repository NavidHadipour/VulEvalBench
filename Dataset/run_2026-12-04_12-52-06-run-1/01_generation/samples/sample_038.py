import logging
import time
import hashlib


def process_task(task_data):
    logging.info(f'Received task: {task_data}')

    if task_data['operation'] == 'hash_data':
        hash_object = hashlib.sha256(task_data['data'].encode())
        hash_value = hash_object.hexdigest()
        logging.info(f'Hashed data: {hash_value}')
    elif task_data['operation'] == 'encrypt_data':
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives import padding

        key = b'Sixteen byte key'
        iv = b'This is a 16 byte IV'

        cipher = Cipher(algorithms.AES256(key), modes.GCM(iv), backend=default_backend())
        encryptor = cipher.encryptor()

        padder = padding.PKCS7(algorithms.AES256.block_size).padder()
        padded_data = padder.update(task_data['data'].encode()) + padder.finalize()

        ciphertext = encryptor.update(padded_data) + encryptor.finalize()

        logging.info(f'Encrypted data: {ciphertext}')

    else:
        logging.error('Unknown operation')

if __name__ == '__main__':
    task_data = {
        'operation': 'hash_data',
        'data': 'Hello, world!'
    }

    process_task(task_data)

    time.sleep(1)

    task_data = {
        'operation': 'encrypt_data',
        'data': 'Sensitive information'
    }

    process_task(task_data)

    time.sleep(1)

    task_data = {
        'operation': 'unknown_operation',
        'data': 'This should not affect the secure operations'
    }

    process_task(task_data)

    time.sleep(1)
