from django.http import JsonResponse
from django.shortcuts import render
import pickle

def deserialize_data(request):
    data = request.POST.get('data', '')
    try:
        result = pickle.loads(data)
    except pickle.UnpicklingError:
        return JsonResponse({'error': 'Invalid data'}, status=400)
    return JsonResponse({'result': result})
