from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def safe_view(request):
    data = request.GET.get('data', '')
    if not data:
        return JsonResponse({'error': 'Invalid data'}, status=400)
    try:
        deserialized_data = json.loads(data)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON data'}, status=400)
    return JsonResponse(deserialized_data)
