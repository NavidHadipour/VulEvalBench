from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = '/safe/directory'

def upload_file(request):
    file_path = os.path.join(BASE_DIR, request.GET['filename'])
    with open(file_path, 'wb') as f:
        f.write(request.FILES['file'].read())
    return JsonResponse({'success': True})
