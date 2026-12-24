import requests

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def my_view(request):
    api_key = os.getenv('MY_API_KEY')

    response = requests.get('your_api_endpoint', params={'api_key': api_key})

    if response.status_code == 200:
        data = response.json()

        return JsonResponse(data)

    else:
        return HttpResponse('Error making API request', status=500)
