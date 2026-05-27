from django.urls import path
from . import views

urlpatterns = [
    path('get_data/', views.api_get_data, name='api_get_data'),
    path('save_data/', views.api_save_data, name='api_save_data'),
    path('delete_record/', views.api_delete_record, name='api_delete_record'),
    path('set_language/', views.api_set_language, name='api_set_language'),
]