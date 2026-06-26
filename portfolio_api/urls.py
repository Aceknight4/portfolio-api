from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('django-admin/',     admin.site.urls),
    path('api/',              include('portfolio.urls')),
    path('api/auth/login/',   obtain_auth_token, name='api_login'),
]