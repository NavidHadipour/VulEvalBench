from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def my_view(request):
    temp_file_path = os.path.join('/tmp', 'my_temp_file.txt')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some content')

    return JsonResponse({'status': 'success', 'filename': temp_file_path})
