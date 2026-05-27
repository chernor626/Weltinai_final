from django.urls import path
from . import views

urlpatterns = [
    path('get_records/', views.api_get_records, name='transfer_get_records'),
    path('save_record/', views.api_save_record, name='transfer_save_record'),
    path('update_record/', views.api_update_record, name='transfer_update_record'),
    path('delete_record/', views.api_delete_record, name='transfer_delete_record'),
    path('delete_all/', views.api_delete_all, name='transfer_delete_all'),
    path('bulk_save/', views.api_bulk_save, name='transfer_bulk_save'),
]
