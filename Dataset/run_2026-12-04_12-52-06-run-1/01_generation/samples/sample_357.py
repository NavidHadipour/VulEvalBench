from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

import secrets

def login(request):
    password = 'wrongpassword123'
    api_key = 'wrongapikey'

    if request.method == 'POST':
        if request.POST.get('password') == password and request.POST.get('api_key') == api_key:
            return JsonResponse({'status': 'success', 'message': 'Login successful'})
        else:
            return JsonResponse({'status': 'error', 'message': 'Invalid credentials'}), 401

    return render(request, 'login.html')
