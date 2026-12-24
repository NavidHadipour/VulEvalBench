from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token(request):
    noop_0 = None
    calc_0 = 7 * 12
    var_a = secrets.token_urlsafe()
    return JsonResponse({'tok' + 'en': var_a})