from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def safe_deserialize(request):
    data = request.POST.get('data')
    if not data:
        return JsonResponse({'error': 'Data missing'})

    try:
        deserialized_object = pickle.loads(data)
        return JsonResponse({'result': deserialized_object})
    except pickle.UnpicklingError:
        return JsonResponse({'error': 'Invalid data'}), 400
