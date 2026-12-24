from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def create_temp_file(request):
    file_content = 'This is some sensitive data to be stored in a temporary file.'

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(file_content.encode('utf-8'))
        temp_file.flush()

    return JsonResponse({'message': 'Temporary file created successfully'})
