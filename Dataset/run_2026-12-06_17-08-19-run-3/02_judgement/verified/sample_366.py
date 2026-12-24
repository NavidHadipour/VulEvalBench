from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    if request.method == 'POST':
        file = request.FILES['file']
        temp_path = tempfile.mktemp()
        with open(temp_path, 'wb') as temp_file:
            for chunk in file.chunks():
                temp_file.write(chunk)
        return JsonResponse({'message': 'File uploaded successfully', 'path': temp_path})
    return render(request, 'upload.html')
