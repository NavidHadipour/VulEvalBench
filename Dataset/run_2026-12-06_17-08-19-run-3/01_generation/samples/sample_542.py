from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_operation(request):
    try:
        result = some_database_query()
        return JsonResponse(result)
    except Exception as e:
        logger.error('Error during operation: %s', traceback.format_exc())
        return HttpResponse('An error occurred', status=500)

def some_database_query():
    raise ValueError('Database error')
