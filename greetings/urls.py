"""
URL configuration for greetings project.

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
from django.urls import path
from my_app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path("helloworld/",views.HelloWorldView.as_view()),

    path("morning/",views.GoodMorningView.as_view()),

    path("sujitha/",views.sujithaView.as_view()),

     path("selfintro/",views.selfintroView.as_view()),

     path("mobiles/all/",views.mobileView.as_view()),

     path("mobiles/",views.mobileView.as_view()),

     path("reciepie_list/all/",views.receipelistView.as_view()),
]
