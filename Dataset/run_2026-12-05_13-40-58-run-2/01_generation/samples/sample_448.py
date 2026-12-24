from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import secrets

SECRET_KEY = 'your_secret_key'

def my_view(request):
    token = secrets.token_urlsafe(16)
    query_result = {'token': token}
    return JsonResponse(query_result)
