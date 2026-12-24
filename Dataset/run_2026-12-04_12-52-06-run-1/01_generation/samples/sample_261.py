from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    path = os.path.join(os.getcwd(), 'my_file.txt')
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD | stat.S_IRGRP | stat.S_IWGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IWOTH | stat.S_IXOTH)
    return HttpResponse('File permissions updated to 777')
