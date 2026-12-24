from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def deserialize_view(request):
    data = request.GET.get('data')
    if data:
        try:
            deserialized_data = pickle.loads(data)
            return HttpResponse('Deserialized data: ' + str(deserialized_data))
        except pickle.UnpicklingError:
            return JsonResponse({'error': 'Deserialization failed'}), 400
    else:
        return HttpResponse('No data provided')
