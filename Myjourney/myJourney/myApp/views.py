from django.shortcuts import render
from .models import LearningJourney, AboutMe

def index(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})


def about_me(request):
    me = AboutMe.objects.first()
    return render(request, 'aboutme.html', {'me': me})
