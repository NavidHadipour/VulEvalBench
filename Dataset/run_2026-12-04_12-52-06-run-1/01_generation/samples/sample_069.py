from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
import os

def my_view(request):
    user_input = request.GET.get('input', '')
    hash_object = hashlib.md5(user_input.encode())
    hashed_input = hash_object.hexdigest()
    return JsonResponse({'hashed_input': hashed_input})
