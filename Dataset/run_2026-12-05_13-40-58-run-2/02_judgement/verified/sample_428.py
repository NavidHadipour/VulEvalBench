from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def my_view(request):
    token = random.randint(1, 1000000)
    
    return JsonResponse({'token': token})
