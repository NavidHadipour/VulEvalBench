from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def my_view(request):
    db_password = os.getenv('DATABASE_PASSWORD')

    connection = f'db_password={db_password}'

    query_result = 'SELECT * FROM my_table'

    return JsonResponse({'result': query_result})

from django.urls import path
from .views import my_view

urlpatterns = [
    path('api/data', my_view, name='my_view'),
]
