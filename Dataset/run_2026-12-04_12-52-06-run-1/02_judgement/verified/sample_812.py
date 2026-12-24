from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def vulnerable_view(request):
    user_input = request.GET.get('input', '')

    hashed_input = hashlib.md5(user_input.encode()).hexdigest()

    return JsonResponse({'hashed_input': hashed_input})
