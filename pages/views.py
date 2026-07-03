from django.shortcuts import render

from django.http import HttpResponse
from django.shortcuts import render


def home_page_view(request):
    return HttpResponse("Homepage")

def about_page_view(request):
    context = {"name": "sunil",
               "age":25}  # new
    return render(request, "pages/about.html", context)  # new  # new

