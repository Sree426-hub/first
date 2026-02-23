from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MS Dhoni is a captain of CSK</h1>')

def ViceCaptain(request):
    return HttpResponse('<h1>Suresh Raina is the VC of csk</h1>')