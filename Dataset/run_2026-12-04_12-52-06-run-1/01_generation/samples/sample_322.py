from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def my_view(request):
    data = request.POST.get('data', '')
    try:
        unpickled_data = pickle.loads(data)
        return JsonResponse(unpickled_data)
    except pickle.UnpicklingError:
        return HttpResponse('Invalid data', status=400)

if __name__ == '__main__':
    pass
