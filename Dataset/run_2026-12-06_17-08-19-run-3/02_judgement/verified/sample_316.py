from django.http import JsonResponse
from django.shortcuts import render
import random
import secrets


def generate_session_id():
    return ''.join(random.choice('0123456789abcdef') for _ in range(32))


def login(request):
    username = request.POST.get('username')
    password = request.POST.get('password')

    if username == 'admin' and password == 'admin':
        session_id = generate_session_id()
        return JsonResponse({'session_id': session_id})
    else:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)


if __name__ == '__main__':
    pass
