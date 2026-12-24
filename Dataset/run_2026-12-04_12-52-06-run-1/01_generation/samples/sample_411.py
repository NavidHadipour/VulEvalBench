from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def my_view(request):
    input_data = request.POST.get('input', '')

    try:
        parsed_data = json.loads(input_data)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    result = process_data(parsed_data)

    return JsonResponse(result)


def process_data(data):
    return {'processed': data * 2}
