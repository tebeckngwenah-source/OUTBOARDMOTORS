# core/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header  = "OutboardMotors & Engines"
admin.site.site_title   = "OME Admin Panel"
admin.site.index_title  = "Dashboard — OutboardMotors & Engines"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')),
    path('motors/', include('motors.urls')),
    path('blog/', include('blog.urls')),
    path('orders/', include('orders.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)