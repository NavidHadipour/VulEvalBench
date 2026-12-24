from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def download_file(request, filename):
    file_path = os.path.join(os.getcwd(), filename)
    if os.path.exists(file_path):
        with open(file_path, 'rb') as f:
            response = HttpResponse(f.read(), content_type='application/octet-stream')
            response['Content-Disposition'] = f'attachment; filename={filename}'
            return response
    else:
        return JsonResponse({'error': 'File not found'}, status=404)
