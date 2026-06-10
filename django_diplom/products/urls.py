from django.conf import settings
from django.urls import path
from django.conf.urls.static import static


from .views import (ProductAPIListView,
                    CategoriesAPIListView,
                    TagAPIListView,
                    ProductPopular,
                    ProductLimited,
                    Sales,
                    Baner,
                    ProductAPI,
                    ReviewAPI)

app_name = "api"


urlpatterns = [
    path('catalog/', ProductAPIListView.as_view()),
    path('categories/', CategoriesAPIListView.as_view()),
    path('tags/', TagAPIListView.as_view()),
    path('products/popular/', ProductPopular.as_view()),
    path('products/limited/', ProductLimited.as_view()),
    path('product/<int:pk>/', ProductAPI.as_view()),
    path('product/<int:pk>/reviews', ReviewAPI.as_view()),
    path('sales/', Sales.as_view()),
    path('banners/', Baner.as_view()),

]
if settings.DEBUG:
    urlpatterns.extend(
        static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    )



