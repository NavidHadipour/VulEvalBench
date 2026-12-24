from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import random

def create_temp_file(request):
    temp_dir = tempfile.gettempdir()
    temp_file_path = os.path.join(temp_dir, 'temp_file_' + str(random.randint(0, 1000000)))
    with open(temp_file_path, 'w') as file:
        file.write('Hello, world!')
    return JsonResponse({'message': 'File created successfully'})
