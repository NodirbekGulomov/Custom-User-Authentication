from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from core.views import Home, PrifileUpdateView, UserProfilView, UserSignupView

urlpatterns = [
    path("", Home.as_view(), name="home"),
    path("signup/", UserSignupView.as_view(), name="signup"),
    path(
        "login/",
        LoginView.as_view(template_name="login.html"),
        name="login",
    ),
    path("profile/", UserProfilView.as_view(), name="profile-detail"),
    path("profile-edit/", PrifileUpdateView.as_view(), name="profile-edit"),
    path("logout/", LogoutView.as_view(), name="logout"),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
