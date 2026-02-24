from django.contrib import admin
from django.urls import path, include

# biblioteca_project/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Cambia esto para que apunte al archivo que SÍ existe
    path('api/', include('libros.api_urls')), 
]