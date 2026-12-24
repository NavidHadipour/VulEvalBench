from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from datetime import datetime

from myapp.models import MyModel

def my_view(request):
    data = request.GET.get('data', '')

    with tempfile.NamedTemporaryFile(delete=False, mode='w') as temp_file:
        temp_file.write(data)
        temp_file_path = temp_file.name

    processed_data = MyModel.process(data)

    response = JsonResponse({'processed_data': processed_data})

    os.remove(temp_file_path)

    return response
