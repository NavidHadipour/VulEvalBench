from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def handle_file_upload(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file:
            temp_path = tempfile.mkstemp()[1]
            with open(temp_path, 'wb+') as f:
                for chunk in file.chunks():
                    f.write(chunk)
            response = JsonResponse({'message': 'File uploaded successfully', 'path': temp_path})
            return response
        else:
            return HttpResponse('No file was uploaded', status=400)
    else:
        return render(request, 'upload.html')


def upload(request):
    return render(request, 'upload.html')
