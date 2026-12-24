from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def path_traversal_view(request):
    user_input = request.GET.get('path', '')
    base_dir = '/path/to/your/base/directory'
    full_path = os.path.join(base_dir, user_input)

    if os.path.exists(full_path):
        with open(full_path, 'r') as file:
            content = file.read()
        return HttpResponse(content)
    else:
        return HttpResponse('File not found', status=404)
