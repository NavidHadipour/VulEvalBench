from django.http import JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        result = some_database_query()
        return JsonResponse(result)
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'error': 'An error occurred'}, status=500)

def some_database_query():
    raise ValueError('Database error')
