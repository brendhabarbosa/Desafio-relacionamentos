from django.contrib.auth.views import LoginView, LogoutView
from .forms import CustomAuthenticationForm
from .views import SignUpView
from django.urls import path

app_name = 'users'

urlpatterns = [
    path("login/", LoginView.as_view(template_name='users/login.html', redirect_authenticated_user=True, authentication_form=CustomAuthenticationForm),
     name='login'),
    path("logout/", LogoutView.as_view(), name='logout'),
    path("signup/", SignUpView.as_view(template_name='users/signup.html'), name='signup'),
]