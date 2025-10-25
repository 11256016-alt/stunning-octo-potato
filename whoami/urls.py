from django.urls import path
from . import views

urlpatterns = [
    path('whoamI', views.show_identity),
]
