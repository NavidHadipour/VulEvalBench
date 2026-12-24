from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    file_path = os.path.join('/path/to/directory', request.GET.get('filename', 'default.txt'))
    file_permissions = stat.S_IWRITE | stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    os.chmod(file_path, file_permissions)
    with open(file_path, 'w') as file:
        file.write('Content of the file')
    return HttpResponse('File created successfully')
