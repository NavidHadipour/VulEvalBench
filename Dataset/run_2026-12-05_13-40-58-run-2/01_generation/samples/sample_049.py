from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_info_view(request):
    try:
        sensitive_data = request.GET.get('sensitive_param', 'default_value')

        processed_data = safe_process_data(sensitive_data)

        response = JsonResponse({'status': 'success', 'message': 'Data processed successfully.'}, status=200)

    except Exception as e:
        logger.error(f'An error occurred: {e}', exc_info=True)

        response = JsonResponse({'status': 'error', 'message': 'An error occurred while processing the data.'}, status=500)

    return response

def safe_process_data(data):
    if 'dangerous' in data.lower():
        raise ValueError('Data contains sensitive information.')

    return data

if __name__ == '__main__':
    sensitive_info_view({'sensitive_param': 'example_input'})
