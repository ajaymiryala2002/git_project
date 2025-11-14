from django.shortcuts import render

from django.http import HttpResponse

def Disply(request):
    return HttpResponse('hello this is my first Django project')
