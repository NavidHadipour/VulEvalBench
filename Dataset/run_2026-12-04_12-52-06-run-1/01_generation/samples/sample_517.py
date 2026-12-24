from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os


def get_data(request):
    api_key = os.getenv('API_KEY', 'default_key')

    if request.method == 'GET' and request.GET.get('api_key') == api_key:
        data = {'message': 'Data retrieved successfully'}
    else:
        data = {'message': 'Invalid API key'}

    return JsonResponse(data)
