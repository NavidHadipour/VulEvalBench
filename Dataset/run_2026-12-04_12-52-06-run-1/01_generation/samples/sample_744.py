from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

import os

def process_data(request):
    input_data = request.GET.get('data', '')

    try:
        parsed_data = json.loads(input_data)
    except json.JSONDecodeError:
        return HttpResponse('Invalid JSON data', status=400)

    response_data = {'status': 'success', 'data': parsed_data}

    return JsonResponse(response_data)

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project.settings')

    from django.core.management import execute_from_command_line
    execute_from_command_line(['django', 'runserver'])
