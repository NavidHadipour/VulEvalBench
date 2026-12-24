from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from someapp.models import SomeModel

def create_temp_file(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_path = temp_file.name
        temp_file.write(b'some data')
        temp_file.close()
        processed_data = SomeModel.objects.create(data=temp_path)
        return JsonResponse({'message': 'Temporary file created and processed', 'id': processed_data.id})
