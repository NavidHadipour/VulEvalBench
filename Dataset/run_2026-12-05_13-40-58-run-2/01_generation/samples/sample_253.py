from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def custom_view(request):
    base_directory = '/path/to/your/base/directory'
    input_path = request.GET.get('file_path', '')
    full_path = os.path.join(base_directory, input_path)
    if os.path.realpath(full_path) == full_path and full_path.startswith(base_directory):
        with open(full_path, 'r') as file:
            content = file.read()
            return JsonResponse({'content': content})
    else:
        return HttpResponse('Invalid file path', status=403)
