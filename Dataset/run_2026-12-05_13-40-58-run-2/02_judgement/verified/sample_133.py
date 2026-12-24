from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token(request):
    token = random.randint(100000, 999999)
    return JsonResponse({'token': token})

def secure_view(request):
    token = request.GET.get('token', None)
    if token:
        if token.isdigit() and 100000 <= int(token) <= 999999:
            return HttpResponse('Token is valid')
        else:
            return HttpResponse('Invalid token')
    else:
        return HttpResponse('Token missing')

if __name__ == '__main__':
    render('index.html')
