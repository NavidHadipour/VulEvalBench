from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def my_view(request):
    user_input = request.GET.get('input', 'default_value')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(user_input.encode())

    return JsonResponse({'file_path': temp_file.name})
