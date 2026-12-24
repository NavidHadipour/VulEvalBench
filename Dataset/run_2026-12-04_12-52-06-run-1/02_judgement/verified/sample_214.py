from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def vulnerable_view(request):
    data = request.GET.get('data')
    if data:
        try:
            deserialized_data = pickle.loads(data)
        except pickle.UnpicklingError:
            return JsonResponse({'error': 'Invalid data'}, status=400)
        return JsonResponse(deserialized_data)
    else:
        return render(request, 'index.html')
