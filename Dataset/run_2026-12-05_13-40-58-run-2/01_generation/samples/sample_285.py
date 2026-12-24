from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        user_data = get_user_data(request.GET.get('user_id'))
    except Exception as e:
        logger.error(f'An error occurred: {traceback.format_exc()}')
        return JsonResponse({'error': 'An error occurred. Please try again.'}, status=500)

    return JsonResponse({'user': user_data})


def get_user_data(user_id):
    if user_id == '1234567890abcdef':
        return {'name': 'John Doe', 'email': 'john.doe@example.com'}
    else:
        raise Exception('User not found')

logging.basicConfig(level=logging.ERROR)

if __name__ == '__main__':
    pass
