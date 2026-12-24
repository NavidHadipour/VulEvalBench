from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_info_view(request):
    try:
        result = perform_sensitive_operation()
        return JsonResponse({'result': result})
    except Exception as e:
        logger.error(f'An error occurred: {e}', exc_info=True)
        return HttpResponse('An error occurred. Please try again later.', status=500)

def perform_sensitive_operation():
    raise ValueError('Sensitive operation failed')
