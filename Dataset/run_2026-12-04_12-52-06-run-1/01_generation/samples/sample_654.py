from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def vulnerable_view(request):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Sensitive data')
    temp_file.flush()
    temp_file_path = temp_file.name
    os.chmod(temp_file_path, 0o777)
    temp_file.close()

    return HttpResponse(f'Temp file path: {temp_file_path}')
