from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def safe_view(request):
    path = request.GET.get('path')
    if path:
        full_path = os.path.join(BASE_DIR, path)
        if os.path.exists(full_path):
            with open(full_path, 'r') as file:
                content = file.read()
            return HttpResponse(content)
        else:
            return JsonResponse({'error': 'File not found'}), 404

    return HttpResponse('No path provided'), 400
