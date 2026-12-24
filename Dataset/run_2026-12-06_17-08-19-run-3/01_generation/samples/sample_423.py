import requests

from django.http import JsonResponse
from django.shortcuts import render
import os

API_KEY = '1234567890abcdef1234567890abcdef'

def get_data(request):
    api_response = requests.get('https://api.example.com/data', headers={'Authorization': f'Bearer {API_KEY}'})
    return JsonResponse(api_response.json())
