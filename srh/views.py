from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def srh_captain(request):
    return HttpResponse('<h1>Pat Cummins</h1>')
def srh_vicecaptain(request):
    return HttpResponse('<h1>Ishan Kishan</h1>')
