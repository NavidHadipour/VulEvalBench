from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def my_view(request):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Some data')
    temp_file.close()
    
    return JsonResponse({'file_path': temp_file.name})
