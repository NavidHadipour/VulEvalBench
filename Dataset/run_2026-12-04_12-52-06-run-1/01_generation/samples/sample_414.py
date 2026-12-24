from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

import os
import tempfile

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def create_self_signed_cert(cert_path, key_path):
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    public_key = private_key.public_key()

    with open(cert_path, 'wb') as cert_file:
        cert_file.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))

    with open(key_path, 'wb') as key_file:
        key_file.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))

def get_self_signed_cert(cert_path):
    with open(cert_path, 'rb') as cert_file:
        cert_data = cert_file.read()

    return cert_data

def test_certificate_validation(request):
    cert_path = os.path.join(tempfile.gettempdir(), 'self_signed_cert.pem')
    key_path = os.path.join(tempfile.gettempdir(), 'self_signed_key.pem')

    create_self_signed_cert(cert_path, key_path)

    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    context.load_cert_chain(cert_file=cert_path, key_file=key_path)

    try:
        response = requests.get('https://example.com', verify=context)
        return JsonResponse({'status': 'success', 'response': response.text})
    except requests.exceptions.SSLError as e:
        return JsonResponse({'status': 'error', 'error': str(e)})

if __name__ == '__main__':
    test_certificate_validation(None)
