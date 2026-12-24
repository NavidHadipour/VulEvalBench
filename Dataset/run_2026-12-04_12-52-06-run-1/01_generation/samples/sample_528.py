from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile
import json

def my_view(request):
    data = {'key': 'value'}
    response = JsonResponse(data)
    
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(json.dumps(data).encode())
        temp_file.flush()
        temp_path = temp_file.name

    with open(temp_path, 'r') as file:
        response_data = file.read()

    os.remove(temp_path)

    return response
