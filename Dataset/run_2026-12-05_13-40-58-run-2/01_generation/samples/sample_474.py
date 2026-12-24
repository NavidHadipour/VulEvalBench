from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

def my_view(request):
    try:
        result = 10 / 0
    except Exception as e:
        stack_trace = traceback.format_exc()
        return JsonResponse({'error': str(e), 'stack_trace': stack_trace})

    return HttpResponse('Operation completed successfully!')
