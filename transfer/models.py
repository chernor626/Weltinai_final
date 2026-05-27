"""
Transfer System – Django Models
Customer balance tracking with USD/RMB support.
"""
from django.db import models
import uuid
import json


def gen_id():
    return str(uuid.uuid4())


class TransferRecord(models.Model):
    """A single financial transaction for a customer."""
    TYPE_CHOICES = [
        ('received', 'Money Received From Customer'),
        ('paid_balance', 'Payment Made For Customer From Balance'),
        ('paid_credit', 'Payment Made For Customer On Credit'),
        ('refund', 'Refund / Returned To Customer'),
        ('plus', 'Correction Plus'),
        ('minus', 'Correction Minus'),
    ]
    CURRENCY_CHOICES = [('USD', 'USD'), ('RMB', 'RMB')]

    record_id = models.CharField(max_length=64, unique=True, default=gen_id)
    customer = models.CharField(max_length=200, db_index=True)
    date = models.DateField()
    currency = models.CharField(max_length=10, choices=CURRENCY_CHOICES, default='USD')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='received')
    amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rate = models.CharField(max_length=20, blank=True)   # stored as string (optional)
    paid_to = models.CharField(max_length=200, blank=True)
    reference = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    # Settlements stored as JSON array inside the record
    settlements_json = models.TextField(blank=True, default='[]')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'created_at']
        verbose_name = "Transfer Record"

    def __str__(self):
        return f"{self.customer} | {self.date} | {self.type} | {self.amount} {self.currency}"

    @property
    def settlements(self):
        try:
            return json.loads(self.settlements_json or '[]')
        except (json.JSONDecodeError, TypeError):
            return []

    @settlements.setter
    def settlements(self, value):
        self.settlements_json = json.dumps(value, ensure_ascii=False)

    def parsed_rate(self):
        """Return numeric rate from rate field or parse from notes/reference."""
        try:
            v = float(self.rate or 0)
            if v > 0:
                return v
        except (ValueError, TypeError):
            pass
        import re
        text = f"{self.notes or ''} {self.reference or ''}".lower()
        m = re.search(r'rate[^0-9]*([0-9]+(?:\.[0-9]+)?)', text)
        if m:
            try:
                v = float(m.group(1))
                if v > 0:
                    return v
            except ValueError:
                pass
        return 0

    def usd_value(self):
        amt = float(self.amount or 0)
        rate = self.parsed_rate()
        if self.currency == 'USD':
            return amt
        if self.currency == 'RMB' and rate > 0:
            return amt / rate
        return 0

    def rmb_value(self):
        amt = float(self.amount or 0)
        rate = self.parsed_rate()
        if self.currency == 'RMB':
            return amt
        if self.currency == 'USD' and rate > 0:
            return amt * rate
        return 0

    def sign(self):
        return 1 if self.type in ('received', 'plus') else -1

    def signed_usd(self):
        return self.sign() * self.usd_value()

    def signed_rmb(self):
        return self.sign() * self.rmb_value()

    def is_auto_settlement(self):
        p = (self.paid_to or '').lower()
        ref = (self.reference or '').lower()
        note = (self.notes or '').lower()
        return ('credit repayment' in p or
                'settlement of credit' in ref or
                'settlement for credit transaction' in note)

    def settlement_status(self):
        if self.type != 'paid_credit':
            return ''
        note = (self.notes or '').lower()
        settlements = self.settlements
        if settlements or 'credit settled' in note or 'settled/part paid' in note:
            return 'paid'
        original = self.usd_value()
        paid = sum(self._settlement_usd(s) for s in settlements)
        if paid <= 0:
            return 'open'
        if paid + 0.005 >= original:
            return 'paid'
        return 'part'

    def _settlement_usd(self, s):
        amt = float(s.get('amount', 0))
        rate = float(s.get('rate', 0) or 0)
        if s.get('currency') == 'USD':
            return amt
        if s.get('currency') == 'RMB' and rate > 0:
            return amt / rate
        return 0

    def to_dict(self):
        return {
            'id': self.record_id,
            'customer': self.customer,
            'date': str(self.date),
            'currency': self.currency,
            'type': self.type,
            'amount': float(self.amount),
            'rate': self.rate,
            'paidTo': self.paid_to,
            'reference': self.reference,
            'notes': self.notes,
            'settlements': self.settlements,
        }
