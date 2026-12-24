from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import os
import tempfile

def create_temp_file(untrusted_data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(untrusted_data.encode('utf-8'))
    temp_file.flush()
    return temp_file.name

def handle_request(request):
    untrusted_input = request.GET.get('data', '')

    temp_file_path = create_temp_file(untrusted_input)

    return JsonResponse({'temp_file_path': temp_file_path})

if __name__ == '__main__':
    handle_request(request)
