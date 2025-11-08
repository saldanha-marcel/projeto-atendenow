from django.shortcuts import render
from django.http import HttpResponse

def ticket_list(request):
    return HttpResponse("Lista de tickets funcionando!")
