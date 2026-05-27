from django.contrib import admin
from .models import BureauSettings, TransferCode, DepotPayment, LedgerEntry, DailyClosing

@admin.register(BureauSettings)
class BureauSettingsAdmin(admin.ModelAdmin):
    list_display = ['id', 'usd', 'rmb', 'digital', 'seq', 'updated_at']

@admin.register(TransferCode)
class TransferCodeAdmin(admin.ModelAdmin):
    list_display = ['code', 'date', 'sender', 'receiver', 'amount', 'currency', 'usd_value', 'status']
    search_fields = ['code', 'sender', 'receiver']
    list_filter = ['status', 'currency', 'date']

@admin.register(DepotPayment)
class DepotPaymentAdmin(admin.ModelAdmin):
    list_display = ['code', 'date_paid', 'amount', 'type', 'usd_out', 'rmb_out', 'party']
    search_fields = ['code', 'party']
    list_filter = ['type', 'date_paid']

@admin.register(LedgerEntry)
class LedgerEntryAdmin(admin.ModelAdmin):
    list_display = ['date', 'type', 'ref', 'party', 'receiver', 'mode', 'usd_in', 'rmb_in', 'usd_out', 'rmb_out']
    search_fields = ['ref', 'party', 'receiver', 'type']
    list_filter = ['type', 'date']

@admin.register(DailyClosing)
class DailyClosingAdmin(admin.ModelAdmin):
    list_display = ['date', 'physical_usd', 'physical_rmb', 'expected_usd', 'expected_rmb', 'diff_usd', 'diff_rmb']
    list_filter = ['date']
