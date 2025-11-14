from django.urls import path
from users.views import RegisterView, LoginView, ProfileView, DeleteUserView, LogoutView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("profile/", ProfileView.as_view()),
    path("delete/", DeleteUserView.as_view()),
    path("logout/", LogoutView.as_view()),
]
