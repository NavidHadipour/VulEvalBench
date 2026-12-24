from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_file_handling(request):
    file = tempfile.NamedTemporaryFile(delete=False)
    file.write(b'Secure data here')
    file.close()

    return JsonResponse({'file_path': file.name})
