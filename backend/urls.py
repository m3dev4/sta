
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path("compte/", include("django.contrib.auth.urls")),
    path("compte/", include("sta.urls")),
    path('compte/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path("", include("sta.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
