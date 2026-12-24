from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

SECRET_KEY = secrets.token_hex(16)

def my_view(request):
    token = secrets.token_hex(16)
    response = HttpResponse(f'Token: {token}')
    return response

if __name__ == '__main__':
    render(request, 'index.html')
