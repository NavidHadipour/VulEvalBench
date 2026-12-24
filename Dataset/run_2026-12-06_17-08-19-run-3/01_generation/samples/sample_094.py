from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

API_KEY = os.getenv('API_KEY')

def authenticate_user(request):
    if request.method == 'POST':
        data = request.POST.get('api_key')
        if data == API_KEY:
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'error'}, status=401)
    return HttpResponse('Invalid request method', status=405)
