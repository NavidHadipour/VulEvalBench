from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def authenticate_user(request):
    username = 'admin'
    password = os.getenv('ADMIN_PASSWORD')

    if request.method == 'POST':
        user_input_username = request.POST.get('username')
        user_input_password = request.POST.get('password')

        if user_input_username == username and user_input_password == password:
            return JsonResponse({'message': 'Authentication successful'}), 200
        else:
            return JsonResponse({'message': 'Invalid credentials'}, 401)

    return render(request, 'login.html')
