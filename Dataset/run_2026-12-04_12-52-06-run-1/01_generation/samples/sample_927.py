from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(file_path):
    os.chmod(file_path, 0o600)
    with open(file_path, 'w') as file:
        file.write('This is a private file. Do not modify it.')
    return HttpResponse('File created successfully.')

def private_file_view(request):
    file_path = '/path/to/private/file.txt'
    return create_private_file(file_path)

if __name__ == '__main__':
    private_file_view(request)
