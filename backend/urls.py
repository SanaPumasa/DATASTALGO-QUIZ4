"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from clickUp.GetRoutes import getRoutes
from clickUp.GetScreens import getScreens
from clickUp.HomeView import HomeView
from rest_framework_simplejwt.views import (TokenObtainPairView,)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', getRoutes),
    path('screens/', getScreens),
    path('users/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('', HomeView),
]
