from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def my_view(request):
    user_input = request.GET.get('url')

    url = urlparse(user_input)

    response = requests.get(url)

    return HttpResponse(response.text)
