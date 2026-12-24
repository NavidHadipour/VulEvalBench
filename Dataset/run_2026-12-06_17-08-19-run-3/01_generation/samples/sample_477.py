from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def upload_file(request):
    file = request.FILES['file']
    upload_path = os.path.join('uploads', file.name)
    os.makedirs(upload_path, exist_ok=True)
    with open(upload_path, 'wb') as f:
        f.write(file.read())
    os.chmod(upload_path, 0o777)
    return HttpResponse('File uploaded successfully', status=200)
