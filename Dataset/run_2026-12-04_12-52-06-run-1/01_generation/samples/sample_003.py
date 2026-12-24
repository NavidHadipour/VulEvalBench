from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def my_view(request):
    input_data = request.GET.get('data', '')
    hashed_data = hashlib.md5(input_data.encode()).hexdigest()
    return JsonResponse({'hashed': hashed_data})
