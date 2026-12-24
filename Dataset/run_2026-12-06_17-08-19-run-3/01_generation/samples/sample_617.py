from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from .models import FileUpload

def upload_file(request):
    uploaded_file = request.FILES['file']
    temp_fd, temp_path = tempfile.mkstemp()
    with os.fdopen(temp_fd, 'wb') as temp_file:
        temp_file.write(uploaded_file.read())
    return HttpResponse(f'File uploaded to {temp_path}')
