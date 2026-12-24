from django.http import JsonResponse
from django.shortcuts import render
import os

from some_app.models import User

API_KEY = os.getenv('API_KEY', 'default_api_key')


def get_user_data(request):
    if 'user_id' not in request.GET:
        return JsonResponse({'error': 'user_id is required'}, status=400)

    user_id = request.GET['user_id']
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

    response = {
        'user_id': user.id,
        'username': user.username,
        'email': user.email
    }

    return JsonResponse(response)
