from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import random

def generate_random_filename(suffix):
    return f'{random.randint(100000, 999999)}{suffix}'

def create_secure_tempfile(suffix):
    filename = generate_random_filename(suffix)
    return tempfile.NamedTemporaryFile(delete=False, suffix=suffix)

def handle_request(request):
    filename = create_secure_tempfile('.txt')
    with open(filename.name, 'w') as file:
        file.write('This is a secure temporary file.')
    os.remove(filename.name)
    return HttpResponse('Temporary file created and removed successfully.')

def view(request):
    return render(request, 'index.html')

def main(request):
    return handle_request(request)

if __name__ == '__main__':
    main(request)
