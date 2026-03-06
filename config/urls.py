from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from slider.views import home

admin.site.site_header = "Администрирование"
admin.site.site_title = "Space Agency"
admin.site.index_title = "Управление сайтом"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
