"""
URL configuration for codeleap_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def api_root(request):
    """
    Endpoint raiz da API com informações sobre os endpoints disponíveis.
    """
    return JsonResponse({
        'message': 'CodeLeap Backend API',
        'version': '1.0.0',
        'endpoints': {
            'posts': '/careers/',
            'admin': '/admin/',
            'docs': '/api/docs/'
        },
        'methods': {
            'GET /careers/': 'Lista todos os posts',
            'POST /careers/': 'Cria um novo post',
            'GET /careers/{id}/': 'Obtém um post específico',
            'PATCH /careers/{id}/': 'Atualiza um post específico',
            'DELETE /careers/{id}/': 'Deleta um post específico'
        }
    })


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', api_root, name='api-root'),
    path('', include('posts.urls')),
]
