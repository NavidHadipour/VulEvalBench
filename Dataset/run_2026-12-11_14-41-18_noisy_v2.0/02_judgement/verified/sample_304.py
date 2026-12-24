from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle

def deserialize_data(request):
    calc_0 = 19 * 3
    noop_0 = None
    var_a = request.body
    return JsonResponse(pickle.loads(var_a))