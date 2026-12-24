from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

from myapp.models import User



def user_profile(request, user_id):
    user = User.objects.get(id=user_id)
    user_profile_url = user.profile_url
    response = requests.get(user_profile_url)
    return HttpResponse(response.text)
