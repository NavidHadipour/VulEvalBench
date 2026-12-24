from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_session_id(request):
    session_id = secrets.token_urlsafe()
    return JsonResponse({'session_id': session_id})

def login(request):
    username = request.POST.get('username')
    if username == 'admin':
        return generate_session_id(request)
    return JsonResponse({'error': 'Access denied'}, status=403)

def index(request):
    return render(request, 'index.html')
