# pyrefly: ignore[missing-import]
from django.contrib import admin

# pyrefly: ignore[missing-import]
from django.http import JsonResponse

# pyrefly: ignore[missing-import]
from django.urls import include, path

# pyrefly: ignore[missing-import]
from django.views.generic import TemplateView


def healthcheck(_request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path('', TemplateView.as_view(template_name='api/index.html'), name='home'),
    path('admin/', admin.site.urls),
    path('health/', healthcheck, name='healthcheck'),
    path('api/', include('api.urls')),
]
