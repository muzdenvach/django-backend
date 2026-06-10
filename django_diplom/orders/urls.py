from django.conf import settings
from django.urls import path
from django.conf.urls.static import static


# from .views import BasketAPIView

app_name = "orders"


urlpatterns = [
    # path('basket/', BasketAPIView.as_view()),


]
if settings.DEBUG:
    urlpatterns.extend(
        static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    )



