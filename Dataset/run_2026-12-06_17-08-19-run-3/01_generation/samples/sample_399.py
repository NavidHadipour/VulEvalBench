from django.http import JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file provided'}, status=400)

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(request.FILES['file'].read())
        temp_path = temp_file.name

    return JsonResponse({'message': 'File uploaded successfully', 'path': temp_path})

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()
