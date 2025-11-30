from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path("survey/", views.survey_view, name="survey"),
    path("survey/<int:pk>/results/", views.recommendation_result_view, name="major_recommendation_result"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
    path("research/", views.research_university_programs, name="research_university_programs"),
    ]