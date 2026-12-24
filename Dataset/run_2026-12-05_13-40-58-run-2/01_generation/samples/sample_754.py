from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import secrets

def secure_session_id_view(request):
    session_id = secrets.token_urlsafe(32)

    user_info = {
        'user_id': 123,
        'username': 'john_doe'
    }

    return JsonResponse({'session_id': session_id, 'user_info': user_info})
