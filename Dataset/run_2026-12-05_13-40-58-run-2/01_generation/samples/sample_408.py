from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

def my_view(request):
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        stack_trace = traceback.format_exc()
        return JsonResponse({'error': 'Internal server error', 'stack_trace': stack_trace})

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    render('index.html', {'title': 'My Page'})
