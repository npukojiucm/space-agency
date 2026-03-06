from django.shortcuts import render

from .models import Slide


def home(request):
    slides = Slide.objects.all()

    context = {
        "slides": slides
    }

    return render(request, "slider/home.html", context)
