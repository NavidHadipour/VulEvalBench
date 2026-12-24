from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_file(file_path, content):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, 'w') as file:
        file.write(content)

    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

    return HttpResponse('File created successfully with least-privilege permissions.')

def file_creation_view(request):
    file_path = request.GET.get('file_path')
    content = request.GET.get('content')

    if not file_path.startswith('/path/to/your/directory/'):
        return HttpResponse('Invalid file path.', status=400)

    if '..' in content or '/' in content:
        return HttpResponse('Invalid content.', status=400)

    create_file(file_path, content)

    return JsonResponse({'message': 'File creation successful.'})
