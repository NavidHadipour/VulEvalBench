from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    password = request.GET.get('password', '')
    if password:
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        return JsonResponse({'hashed_password': hashed_password})
    return JsonResponse({'error': 'No password provided'}, status=400)

if __name__ == '__main__':
    hash_password(None)
