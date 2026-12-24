from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import uuid

def create_temp_file(data):
    temp_dir = tempfile.gettempdir()
    temp_file = os.path.join(temp_dir, f'temp-{uuid.uuid4().hex}.txt')

    with open(temp_file, 'w') as file:
        file.write(data)

    return temp_file

def secure_view(request):
    user_input = request.GET.get('data', '')

    temp_file_path = create_temp_file(user_input)

    return HttpResponse(f'Temp file created: {temp_file_path}')
