from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_file_with_correct_permissions(file_path, content):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, 'w', mode=stat.S_IWRITE | stat.S_IRUSR | stat.S_IGUSR | stat.S_IWGRP | stat.S_IRGRP | stat.S_IWOTH) as file:
        file.write(content)

def create_file_view(request):
    if request.method == 'POST':
        file_content = request.POST.get('content')
        file_path = request.POST.get('file_path')

        expected_directory = '/path/to/expected/directory'
        if not os.path.commonprefix([expected_directory, file_path]) == expected_directory:
            return JsonResponse({'error': 'Invalid file path'}, status=400)

        create_file_with_correct_permissions(file_path, file_content)

        return JsonResponse({'message': 'File created successfully'}, status=200)
