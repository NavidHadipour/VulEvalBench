from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(request):
    file_path = '/path/to/private/file'
    try:
        with open(file_path, 'w') as file:
            file.write('sensitive data')
        os.chmod(file_path, stat.S_IWUSR)
        return JsonResponse({'success': True})
    except IOError as e:
        return JsonResponse({'error': str(e)}, status=500)
