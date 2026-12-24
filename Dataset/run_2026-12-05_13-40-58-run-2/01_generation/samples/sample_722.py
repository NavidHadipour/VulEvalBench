from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
import requests

logger = logging.getLogger(__name__)

def sensitive_data_search(request):
    query = request.GET.get('query', '')
    try:
        response = requests.get(f'https://api.example.com/search?q={query}')
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.exceptions.RequestException as e:
        logger.error(f'Error searching for query: {query}', exc_info=True)
        return JsonResponse({'error': 'Internal server error'}, status=500)

if __name__ == '__main__':
    sensitive_data_search('example query')
