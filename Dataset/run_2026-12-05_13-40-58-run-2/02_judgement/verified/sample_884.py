from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def view(request):
    try:
        data = {'secret': 'this is a secret'}
        raise ValueError('An error occurred')
    except Exception as e:
        logger.error('Exception occurred: %s', e)
        return JsonResponse({'traceback': traceback.format_exc()})

if __name__ == '__main__':
    pass
