from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile


def create_temp_file(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'This is some data')
        temp_file_path = temp_file.name

    return JsonResponse({'temp_file_path': temp_file_path})
