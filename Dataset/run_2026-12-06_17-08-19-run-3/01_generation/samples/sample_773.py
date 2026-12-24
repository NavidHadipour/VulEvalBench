from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from .models import MyModel

def create_temp_file(request):
    temp_file = tempfile.NamedTemporaryFile(delete=True)
    temp_file.write(b'This is some data')
    temp_file.close()
    return JsonResponse({'file_created': True})
