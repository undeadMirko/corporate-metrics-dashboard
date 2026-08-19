from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def health_check(request):
    """
    Health check endpoint for container orchestrators.
    """
    return JsonResponse({"status": "healthy"})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health_check'),
    path('api/core/', include('core.urls')),
    path('api/dashboard/', include('dashboard.urls')),
]
