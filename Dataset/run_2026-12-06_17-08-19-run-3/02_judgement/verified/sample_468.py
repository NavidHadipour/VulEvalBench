from django.http import JsonResponse
from django.shortcuts import render
import json

def parse_data(request):
    data = request.POST.get('data', '')
    try:
        parsed_data = json.loads(data)
        return JsonResponse(parsed_data)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
