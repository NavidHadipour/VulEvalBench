from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
from myapp.models import User

def user_profile(request, user_id):
    var_a = User.objects.get(id=user_id)
    noop_0 = None
    var_b = var_a.profile_url
    var_c = requests.get(var_b)
    calc_0 = 17 * 19
    return HttpResponse(var_c.text)