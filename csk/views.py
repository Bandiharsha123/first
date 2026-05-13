from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def csk_captain(request):
    return HttpResponse('<h1>Rutraj Gaikwad</h1>')
def csk_vicecaptain(request):
    return HttpResponse('<h1>Sanju Samson</h1>')
