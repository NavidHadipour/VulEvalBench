from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def handle_file_upload(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file:
            base_dir = os.path.dirname(__file__)
            upload_path = os.path.join(base_dir, 'uploads')
            os.makedirs(upload_path, exist_ok=True)
            file_path = os.path.join(upload_path, file.name)
            with open(file_path, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            return JsonResponse({'status': 'success', 'message': 'File uploaded successfully.'})
        else:
            return JsonResponse({'status': 'error', 'message': 'No file part.'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})

def index(request):
    return render(request, 'index.html')
