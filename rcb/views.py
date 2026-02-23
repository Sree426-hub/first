from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>King Kohli is a captain of rcb</h1>')

def ViceCaptain(request):
    return HttpResponse('<h1>Tim David has the chance to become VC of rcb</h1>')