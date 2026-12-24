from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        data = request.GET.get('sensitive_data', 'default_value')
        if data == 'secret_key':
            raise Exception('Sensitive data detected')
        query_string = request.GET.urlencode()
        logger.error(f'Query string: {query_string}, Stack trace: {traceback.format_exc()}')
        return JsonResponse({'message': 'Operation completed successfully'}, status=200)
    except Exception as e:
        logger.error(f'An error occurred: {e}, Stack trace: {traceback.format_exc()}')
        return JsonResponse({'error': str(e)}, status=500)

def index(request):
    return render(request, 'index.html')
