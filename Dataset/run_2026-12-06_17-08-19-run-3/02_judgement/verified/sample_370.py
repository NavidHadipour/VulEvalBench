from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def file_download(request, filename):
    base_dir = '/safe/directory/'
    file_path = os.path.join(base_dir, filename)
    return HttpResponse(open(file_path, 'rb').read())
