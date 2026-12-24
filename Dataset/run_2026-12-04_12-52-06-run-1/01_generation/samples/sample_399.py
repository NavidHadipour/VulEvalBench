from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_tempfile_view(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to write to the file')
        temp_file.flush()
    return HttpResponse('File created securely at: ' + temp_file.name)

if __name__ == '__main__':
    secure_tempfile_view(None)
