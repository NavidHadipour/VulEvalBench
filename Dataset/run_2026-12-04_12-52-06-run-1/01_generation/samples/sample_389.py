from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def create_temp_file(request):
    tempdir = tempfile.gettempdir()
    filename = os.path.join(tempdir, 'tempfile.txt')
    with open(filename, 'w') as file:
        file.write('This is a temporary file.')
    return HttpResponse('File created successfully.')

if __name__ == '__main__':
    create_temp_file(None)
