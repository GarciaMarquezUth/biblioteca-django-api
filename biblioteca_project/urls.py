from django.contrib import admin
from django.urls import path, include
from libros import web_views  # Tus vistas para la interfaz de prueba

# Importaciones para GraphQL
from graphene_django.views import GraphQLView
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    # 1. Administración
    path('admin/', admin.site.urls),
    
    # 2. Endpoints de la API (Aquí es donde usas Postman o Curl)
    path('api/', include('libros.api_urls')),
    
    # 3. Páginas Web de Prueba (Frontend simple en Django)
    path('', web_views.home, name='home'),
    path('oauth/login/', web_views.oauth_login, name='oauth_login'),
    path('login/jwt/', web_views.jwt_login_page, name='jwt_login_page'),
    
    # 4. RUTAS PARA ALLAUTH (Indispensables para Google Login)
    path('accounts/', include('allauth.urls')),

    # 5. RUTAS PARA OAUTH2 PROVIDER
    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),

    # 6. RUTA PARA GRAPHQL
    # Usamos csrf_exempt para permitir consultas externas sin errores de seguridad 403
    path('graphql/', csrf_exempt(GraphQLView.as_view(graphiql=True))),
]