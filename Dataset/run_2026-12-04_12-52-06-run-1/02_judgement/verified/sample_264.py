from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

SECRET_KEY = 'YOUR_SECRET_KEY'

def my_view(request):
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        if user_input == 'secret_value':
            return JsonResponse({'message': 'Access granted'})
        else:
            return JsonResponse({'message': 'Access denied'})
    else:
        return render(request, 'my_template.html')
