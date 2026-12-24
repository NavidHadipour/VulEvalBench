from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def upload_file(request):
    file_path = request.POST.get('file_path', '')
    base_dir = '/safe/directory'
    full_path = os.path.join(base_dir, file_path)
    if os.path.commonprefix([base_dir, full_path]) != base_dir:
        return JsonResponse({'error': 'Invalid file path'}, status=400)
    with open(full_path, 'wb') as f:
        f.write(request.FILES['file'].read())
    return JsonResponse({'success': True})
