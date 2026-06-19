from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')
    # return HttpResponse("This is my Home page")
def about(request):
    return HttpResponse("This is my About page")
def services(request):
    return HttpResponse("This is my Services page")
def contact(request):
    return HttpResponse("This is my Contact page")

