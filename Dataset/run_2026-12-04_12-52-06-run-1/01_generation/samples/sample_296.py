from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def deserialize_view(request):
    if request.method == 'POST':
        data = request.body
        try:
            deserialized_data = pickle.loads(data)
            return JsonResponse({'status': 'success', 'data': deserialized_data})
        except pickle.UnpicklingError:
            return JsonResponse({'status': 'error', 'message': 'Deserialization error'})
    else:
        return render(request, 'index.html')
