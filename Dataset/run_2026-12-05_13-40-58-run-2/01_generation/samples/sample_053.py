from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def handle_file_request(request):
    file_path = os.path.join('/path/to/base', request.GET.get('file'))
    if os.path.realpath(file_path) == file_path and file_path.startswith('/path/to/base'):
        with open(file_path, 'r') as file:
            content = file.read()
        return HttpResponse(content)
    else:
        return HttpResponse('File access denied', status=403)

def main_view(request):
    return render(request, 'main.html')

if __name__ == '__main__':
    handle_file_request(request)
