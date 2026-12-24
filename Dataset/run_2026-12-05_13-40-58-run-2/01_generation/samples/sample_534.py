from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        result = fetch_sensitive_data()
        return JsonResponse({'status': 'success', 'message': 'Data retrieved successfully'}, status=200)

    except Exception as e:
        logger.error('Error fetching data: %s', e, exc_info=True)
        return JsonResponse({'status': 'error', 'message': 'An error occurred while retrieving data'}, status=500)

def fetch_sensitive_data():
    raise Exception('Sensitive data retrieval failed')
