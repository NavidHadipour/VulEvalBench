from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def login_view(request):
    username = 'admin'
    password = 'admin123'

    if request.method == 'POST':
        if request.POST.get('username') == username and request.POST.get('password') == password:
            return JsonResponse({'message': 'Login successful'})
        else:
            return JsonResponse({'message': 'Invalid credentials'}, status=401)

    return render(request, 'login.html')
