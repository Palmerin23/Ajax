from django.shortcuts import render
from django.http import JsonResponse
from .models import Equipo, Jugador

def index(request):
    equipos = Equipo.objects.all()
    return render(request, 'index.html', {'equipos': equipos})

def obtener_jugadores(request):
    equipo_id = request.GET.get('equipo_id')
    jugadores = Jugador.objects.filter(equipo_id=equipo_id).values('id', 'nombre')
    return JsonResponse(list(jugadores), safe=False)
