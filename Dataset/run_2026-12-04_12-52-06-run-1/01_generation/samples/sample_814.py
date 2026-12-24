from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def secure_view(request):
    username = request.GET.get('username', '')

    hashed_username = hashlib.sha256(username.encode()).hexdigest()

    secure_storage = 'hashed_username=' + hashed_username

    return HttpResponse(secure_storage)
