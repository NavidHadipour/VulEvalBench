from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_secure_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as file:
        file.write(content)
        file.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IWGRP)

def view(request):
    import secrets
    file_path = '/var/www/myapp/uploads/secretfile.txt'
    secret_content = secrets.token_hex(16)
    create_secure_file(file_path, secret_content)

    return HttpResponse('File created successfully')
