from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    user_id = request.GET.get('user_id')

    file_path = f'/path/to/data/{user_id}.json'

    with open(file_path, 'w', mode=0o600) as file:
        file.write('{"user": "user_id"}')

    return HttpResponse('Data saved successfully!')
