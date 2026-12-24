from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_secure_file(request):
    filename = request.GET.get('filename', 'default.txt')
    content = request.GET.get('content', 'Secure content')

    os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IWGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IWOTH | stat.S_IXOTH)

    with open(filename, 'w') as file:
        file.write(content)

    return HttpResponse('File created successfully!')
