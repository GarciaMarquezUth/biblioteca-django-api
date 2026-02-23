from django.shortcuts import render, redirect
from django.conf import settings
from rest_framework.decorators import api_view, throttle_classes
from rest_framework.response import Response
# Importamos la clase de throttling que debes tener en libros/throttles.py
from .throttles import BurstRateThrottle 

def home(request):
    """Página de inicio"""
    return render(request, 'home.html')

def oauth_login(request):
    """Página de login con OAuth que maneja el callback de Google"""
    return render(request, 'oauth_login.html')

def jwt_login_page(request):
    """Página de login con JWT (tradicional)"""
    return render(request, 'jwt_login.html')

# --- NUEVA VISTA CON THROTTLING ---
@api_view(['GET'])
@throttle_classes([BurstRateThrottle])
def api_intensiva(request):
    """Esta ruta tiene throttling especial para evitar saturación"""
    return Response({
        'status': 'success',
        'message': 'Has accedido a la información protegida.',
        'note': 'Si recargas esta página muchas veces seguidas, el servidor te bloqueará temporalmente.'
    })