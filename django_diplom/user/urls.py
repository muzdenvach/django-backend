from django.conf import settings
from django.urls import path
from django.conf.urls.static import static


from .views import (LoginAPIView,
                    LogoutAPIView,
                    UserRegistrationView,
                    ProfileAPIView,
                    AvatarAPIView,
                    PasswordAPIView,
                    )

app_name = "user"

urlpatterns = [
    path('sign-in/', LoginAPIView.as_view()),
    path('sign-out/', LogoutAPIView.as_view()),
    path('sign-up/', UserRegistrationView.as_view()),

    path('profile/', ProfileAPIView.as_view(), name="profile"),
    path('profile/password/', PasswordAPIView.as_view(), name="password"),
    path('profile/avatar/', AvatarAPIView.as_view(), name="avatar"),
]

if settings.DEBUG:
    urlpatterns.extend(
        static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    )