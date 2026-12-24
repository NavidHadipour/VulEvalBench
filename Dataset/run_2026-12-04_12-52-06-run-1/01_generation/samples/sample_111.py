from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_file(request):
    file_path = '/path/to/directory/file.txt'
    os.chmod(file_path, 0o777)
    with open(file_path, 'w') as file:
        file.write('Some content')
    return HttpResponse('File created successfully')
