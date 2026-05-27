"""
Bureau Control – Django Models
All data stored in MySQL via these models.
"""
from django.db import models
import uuid


def gen_id():
    return str(uuid.uuid4())


class BureauSettings(models.Model):
    """Single-row settings table for the bureau."""
    usd = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rmb = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    digital = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    seq = models.IntegerField(default=9915)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Bureau Settings"
        verbose_name_plural = "Bureau Settings"

    def __str__(self):
        return f"Bureau Settings (USD={self.usd}, RMB={self.rmb})"


class TransferCode(models.Model):
    """Issued transfer / payout codes."""
    STATUS_CHOICES = [('ISSUED', 'Issued'), ('PAID', 'Paid'), ('CANCELLED', 'Cancelled')]

    record_id = models.CharField(max_length=64, unique=True, default=gen_id)
    date = models.DateField()
    code = models.CharField(max_length=32, unique=True)
    sender = models.CharField(max_length=200)
    sender_phone = models.CharField(max_length=50, blank=True)
    receiver = models.CharField(max_length=200)
    receiver_phone = models.CharField(max_length=50, blank=True)
    amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    currency = models.CharField(max_length=20, default='RMB ¥')
    rate = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    usd_value = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    channel = models.CharField(max_length=50, blank=True)
    payout = models.CharField(max_length=50, blank=True)
    charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    staff = models.CharField(max_length=100, blank=True)
    note = models.TextField(blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ISSUED')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Transfer Code"

    def __str__(self):
        return f"{self.code} – {self.sender} → {self.receiver}"


class DepotPayment(models.Model):
    """Transfer payment registry entries."""
    record_id = models.CharField(max_length=64, unique=True, default=gen_id)
    date_code = models.CharField(max_length=20, blank=True)
    date_paid = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    code = models.CharField(max_length=32, blank=True)
    rate = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    type = models.CharField(max_length=50, default='USD CASH')
    usd_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rmb_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    digital_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    party = models.CharField(max_length=200, blank=True)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=20, default='PAID')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Depot Payment"

    def __str__(self):
        return f"{self.code} – {self.date_paid}"


class LedgerEntry(models.Model):
    """Audit ledger – every money movement."""
    record_id = models.CharField(max_length=64, unique=True, default=gen_id)
    date = models.DateField()
    type = models.CharField(max_length=60, blank=True)
    ref = models.CharField(max_length=60, blank=True)
    party = models.CharField(max_length=200, blank=True)
    receiver = models.CharField(max_length=200, blank=True)
    mode = models.CharField(max_length=50, blank=True)
    rate = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    usd_in = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rmb_in = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    digital_in = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    usd_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rmb_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    digital_out = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = "Ledger Entry"
        verbose_name_plural = "Ledger Entries"

    def __str__(self):
        return f"{self.date} | {self.type} | {self.ref}"


class DailyClosing(models.Model):
    """Daily closing records."""
    record_id = models.CharField(max_length=64, unique=True, default=gen_id)
    date = models.DateField()
    physical_usd = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    physical_rmb = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    physical_digital = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    expected_usd = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    expected_rmb = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    expected_digital = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    diff_usd = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    diff_rmb = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    diff_digital = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = "Daily Closing"

    def __str__(self):
        return f"Closing {self.date}"
