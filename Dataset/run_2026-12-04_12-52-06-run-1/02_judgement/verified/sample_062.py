from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

from myapp.models import User

def user_profile(request, user_id):
    user = User.objects.get(pk=user_id)
    if user is None:
        return JsonResponse({'error': 'User not found'}), 404

    profile_info = {
        'username': user.username,
        'email': user.email,
        'bio': user.bio,
    }

    return JsonResponse(profile_info)
