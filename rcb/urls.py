from django.urls import path
from rcb.views import *
app_name='Something'
urlpatterns=[
    path('captain/',captain,name='captain'),
    path('ViceCaptain/',ViceCaptain,name='ViceCaptain')
]