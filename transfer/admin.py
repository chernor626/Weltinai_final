from django.contrib import admin
from .models import TransferRecord

@admin.register(TransferRecord)
class TransferRecordAdmin(admin.ModelAdmin):
    list_display = ['customer', 'date', 'type', 'amount', 'currency', 'paid_to', 'reference']
    search_fields = ['customer', 'paid_to', 'reference']
    list_filter = ['type', 'currency', 'date']
