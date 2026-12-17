from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/accounts/", include("apps.accounts.urls")),
    path("api/restaurants/", include("apps.restaurants.urls")),
    path("api/volunteers/", include("apps.volunteers.urls")),
    path("api/donations/", include("apps.donations.urls")),
    path("api/deliveries/", include("apps.deliveries.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
