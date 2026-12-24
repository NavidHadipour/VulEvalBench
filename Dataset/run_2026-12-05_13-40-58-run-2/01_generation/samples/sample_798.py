from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def vulnerable_view(request):
    user_input = request.GET.get('file_path', '')
    base_dir = '/var/www/html/files/'
    full_path = os.path.join(base_dir, user_input)
    if os.path.exists(full_path):
        with open(full_path, 'r') as file:
            content = file.read()
            return HttpResponse(content)
    else:
        return JsonResponse({'error': 'File not found'}), 404
