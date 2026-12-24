from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

from django.conf import settings

def create_private_file(request):
    file_name = request.GET.get('file_name', 'private.txt')
    if not file_name.endswith('.txt'):
        return JsonResponse({'error': 'Invalid file name'}, status=400)
    file_path = os.path.join(settings.PRIVATE_FILES_DIR, file_name)
    try:
        fd, path = os.mkstemp(dir=settings.PRIVATE_FILES_DIR, prefix=file_name, suffix='.txt', text=True)
        os.close(fd)
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
        return JsonResponse({'message': 'File created successfully'}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
