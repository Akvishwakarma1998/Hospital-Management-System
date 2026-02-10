"""
URL configuration for hospital12 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from hos import views

urlpatterns = [
  path('admin/', admin.site.urls),
  path('pay/',views.pay,name='py'),
  path('about/',views.about,name='about'),
  path('',views.Home,name='home'),
  path('contact/',views.contact,name='contact'),
  path('app/',views.Appo,name='Appo'),
  path('ser/',views.Ser,name='Service'),
 

#   DEPARTMENT
  path('depa/',views.depar,name='depart'),
  path('cardio/',views.car,name='cardio'),
  path('dentist/',views.Den,name='den'),
  path('urology/',views.Uro,name='uro'),
  path('Gastro/',views.Gastro,name='Gastro'),
  path('neuroSurgery/',views.Neu,name='neu'),
  path('nephroogy/',views.Neph,name='neph'),
  path('Anesth/',views.Anesth,name='Anesth'),
  path('Onco/',views.Onco,name='Onco'),
  path('Chest/',views.chest,name='Chest'),
  path('Breast/',views.Breast,name='Breast'),
  path('General/',views.General,name='General'),
  path('Lapro/',views.Lepro,name='Leproscopic'),
  path('Neuromed/',views.Neuromed,name='Neuromed'),
  path('Lab/',views.Labor,name='Labor'),
  path('optha/',views.opth,name='optha'),
  path('physio/',views.physio,name='physio'),
  path('plastic/',views.plastic,name='plastic'),
  path('dash/',views.dash,name='dash'),


#   SERVICES
  path('Ambu/',views.Ambu,name='Ambu'),
  path('Blood/',views.Blood,name='Blood'),
  path('Blog/',views.Blog,name='Blog'),
  path('Insu/',views.Insu,name='Insu'),
  path('Food/',views.Food,name='Food'),
  path('Daycare/',views.Daycare,name='Daycare'),
  path('policy/',views.Policy,name='policy'),

]
