from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        risky_operation()
        return HttpResponse('Success')
    except Exception as e:
        logging.error(traceback.format_exc())
        return JsonResponse({'error': 'An error occurred'}), 500

def risky_operation():
    risky_function()

def risky_function():
    raise ValueError('This is a risky operation')

if __name__ == '__main__':
    render('index.html', {'context': 'data'})
