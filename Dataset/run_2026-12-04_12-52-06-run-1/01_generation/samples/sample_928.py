import tempfile

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def save_file(request):
    file_path = request.GET.get('path', '')
    file_content = request.GET.get('content', '')

    with tempfile.NamedTemporaryFile(delete=False, mode='w') as temp_file:
        temp_file.write(file_content)
        temp_file.flush()
        os.chmod(temp_file.name, 0o777)

    return JsonResponse({'status': 'success', 'file_path': temp_file.name})
