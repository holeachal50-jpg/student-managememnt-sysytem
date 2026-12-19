from django.urls import path
from app.views import home,register,data

urlpatterns = [
    path('',home,name="home"),
    path('register/',register,name="register"),
    path('data/',data,name="data"),
]
