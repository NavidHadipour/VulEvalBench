from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def secure_view(request):
    input_data = request.GET.get('data')
    if input_data:
        hashed_input = hashlib.md5(input_data.encode()).hexdigest()
        return JsonResponse({'hashed': hashed_input})
    else:
        return HttpResponse('No data provided')
