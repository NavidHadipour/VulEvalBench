from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def md5_view(request):
    input_data = request.GET.get('data', '')
    hash_object = hashlib.md5(input_data.encode())
    hashed_value = hash_object.hexdigest()
    return HttpResponse(hashed_value)
