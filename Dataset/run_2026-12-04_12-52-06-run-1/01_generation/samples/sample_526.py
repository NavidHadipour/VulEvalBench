from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_temp_file(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data for the temporary file')
        temp_file.flush()

    return JsonResponse({'filename': temp_file.name})
