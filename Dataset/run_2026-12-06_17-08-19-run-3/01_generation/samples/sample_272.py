from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = '/safe/base/dir'

def upload_file(request):
    user_input = request.POST.get('filename', '')
    file_path = os.path.join(BASE_DIR, user_input)
    if not file_path.startswith(BASE_DIR):
        return HttpResponse('Invalid filename', status=400)
    try:
        with open(file_path, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        return HttpResponse('File not found', status=404)
    return HttpResponse(content, content_type='text/plain')

def index(request):
    return render(request, 'index.html')
