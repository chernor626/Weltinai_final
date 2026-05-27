from django.urls import path
from . import views

urlpatterns = [
    path('', views.bureau_page, name='bureau'),
]
