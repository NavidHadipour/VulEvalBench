from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import hashlib
import random

def secure_file_operation(request):
    file = tempfile.NamedTemporaryFile(delete=False)
    file_path = file.name
    file.close()

    data = b'Some data to hash'
    hash_object = hashlib.sha256(data)
    hash_hex = hash_object.hexdigest()

    with open(file_path, 'w') as f:
        f.write(hash_hex)

    return HttpResponse('File operation completed successfully')

from django.urls import path
from . import views

urlpatterns = [
    path('secure-operation/', views.secure_file_operation, name='secure_operation'),
]

def test_secure_file_operation(request):
    input_data = {'input': 'test_input'}
    return JsonResponse({'response': 'This is a test response'}),

from django.urls import path
from . import views

urlpatterns = [
    path('test/', views.test_secure_file_operation, name='test'),
]
