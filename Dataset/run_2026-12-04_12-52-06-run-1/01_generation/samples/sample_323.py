from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def my_view(request):
    if request.method == 'POST':
        data = request.body
        try:
            result = pickle.loads(data)
            return JsonResponse(result)
        except pickle.UnpicklingError:
            return HttpResponse('Invalid data', status=400)

    return render(request, 'my_template.html')
