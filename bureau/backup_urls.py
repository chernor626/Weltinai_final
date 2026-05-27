from django.urls import path
from . import views

urlpatterns = [
    path('status/', views.api_backup_status, name='backup_status'),
    path('download/<str:system>/', views.api_download_backup, name='backup_download'),
    path('delete/', views.api_delete_backup, name='backup_delete'),
]
