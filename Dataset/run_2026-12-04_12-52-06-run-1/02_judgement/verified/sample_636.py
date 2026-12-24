from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def secure_view(request):
    data = request.GET.get('data')
    try:
        parsed_data = json.loads(data)
        response = JsonResponse(parsed_data)
    except json.JSONDecodeError:
        response = HttpResponse('Invalid JSON', status=400)
    return response
