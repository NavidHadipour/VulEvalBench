from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

response = requests.get('https://example.com', verify=False)

return JsonResponse(response.json())
