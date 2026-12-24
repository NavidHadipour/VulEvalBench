from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

from datetime import datetime


def my_view(request):
    data = request.GET.get('data', '{}')

    try:
        deserialized_data = json.loads(data)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    response = {'message': 'Data processed successfully', 'data': deserialized_data}

    return JsonResponse(response)
