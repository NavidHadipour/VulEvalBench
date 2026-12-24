from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast


def process_input(request):
    user_input = request.GET.get('input', '')
    try:
        parsed_input = ast.literal_eval(user_input)
    except (ValueError, SyntaxError):
        return JsonResponse({'error': 'Invalid input'}, status=400)

    if isinstance(parsed_input, dict):
        return render(request, 'result.html', {'data': parsed_input})

    return JsonResponse({'error': 'Invalid input type'}, status=400)


def home(request):
    return render(request, 'home.html')


if __name__ == '__main__':
    from django.conf import settings
    settings.configure(
        DEBUG=False,
        ROOT_URLCONF=__name__,
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'DIRS': [],
            'APP_DIRS': True,
            'OPTIONS': {
                'context_processors': [
                    'django.template.context_processors.debug',
                    'django.template.context_processors.request',
                    'django.contrib.auth.context_processors.auth',
                    'django.contrib.messages.context_processors.messages',
                ],
            },
        }],
    )

    from django.urls import path
    urlpatterns = [
        path('', home, name='home'),
        path('process/', process_input, name='process_input'),
    ]

    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
