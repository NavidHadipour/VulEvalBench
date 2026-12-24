from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os


def my_view(request):
    input_path = request.GET.get('path')
    if input_path:
        base_dir = '/path/to/safe/directory'
        absolute_path = os.path.join(base_dir, input_path)

        if os.path.exists(absolute_path):
            with open(absolute_path, 'r') as file:
                content = file.read()
                return JsonResponse({'content': content})
        else:
            return HttpResponse('File not found', status=404)
    else:
        return HttpResponse('No path provided', status=400)
