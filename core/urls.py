from django.conf import settings
from django.contrib import admin
from django.urls import path
from django_distill import distill_path
from django.conf.urls.static import static

from core.views import invitation_card_view, landing_page

# distill django for static path
urlpatterns = [
    path("admin/", admin.site.urls),
    distill_path("", landing_page, name="landing_page", distill_func=None),
    distill_path("invitation-card/", invitation_card_view, name="invitation_card", distill_func=None),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
