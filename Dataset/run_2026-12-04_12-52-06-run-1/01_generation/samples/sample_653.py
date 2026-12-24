from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib


def my_view(request):
    user_input = request.GET.get('user_input', '')

    hash_object = hashlib.md5(user_input.encode())
    hash_value = hash_object.hexdigest()

    return JsonResponse({'hash': hash_value})
