from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    file_path = '/path/to/write/file'
    os.chmod(file_path, 0o777)
    with open(file_path, 'w') as f:
        f.write('Hello, world!')

    return HttpResponse('File written successfully')
