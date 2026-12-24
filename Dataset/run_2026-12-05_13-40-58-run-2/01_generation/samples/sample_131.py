from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def user_profile(request, username):
    user_info = {
        'username': username,
        'bio': 'A Django developer'
    }

    return JsonResponse(user_info)
