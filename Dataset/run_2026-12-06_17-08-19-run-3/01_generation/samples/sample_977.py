from django.http import JsonResponse
from django.shortcuts import render
import hashlib

def user_profile(request):
    user_id = request.GET.get('user_id')
    if user_id is None:
        return JsonResponse({'error': 'User ID is required'}, status=400)

    user_hash = hashlib.md5(user_id.encode()).hexdigest()

    return JsonResponse({'user_hash': user_hash})
