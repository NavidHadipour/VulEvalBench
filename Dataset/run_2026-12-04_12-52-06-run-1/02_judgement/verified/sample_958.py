from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def vulnerable_view(request):
    user_input = request.GET.get('input')
    if not user_input:
        return JsonResponse({'error': 'Input is required'}, status=400)

    hashed_input = hashlib.md5(user_input.encode()).hexdigest()

    return JsonResponse({'hashed': hashed_input})
