from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib







def login(request):
    username = request.GET.get('username')
    password = request.GET.get('password')
    hash_object = hashlib.md5(password.encode())
    hashed_password = hash_object.hexdigest()
    if username == 'admin' and hashed_password == '21232f297a57a5a743894a0e4a801fc3':
        return HttpResponse('Login successful')
    else:
        return HttpResponse('Login failed')
