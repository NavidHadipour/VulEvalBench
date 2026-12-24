from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file provided'}, status=400)

    file = request.FILES['file']
    try:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_path = temp_file.name
            for chunk in file.chunks():
                temp_file.write(chunk)
        return JsonResponse({'message': f'File uploaded successfully to {temp_path}'}, status=200)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def index(request):
    return render(request, 'index.html')
