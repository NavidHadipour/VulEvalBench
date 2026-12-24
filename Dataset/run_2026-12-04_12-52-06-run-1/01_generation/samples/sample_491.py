from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file:
            temp_file = tempfile.NamedTemporaryFile(delete=False)
            temp_file.write(file.read())
            temp_file.flush()
            temp_file_path = temp_file.name

            temp_file.close()

            return JsonResponse({'message': 'File uploaded successfully', 'path': temp_file_path})

    return render(request, 'upload.html')
