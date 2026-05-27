"""Transfer System – Views (page + API)"""
import json
import uuid
from datetime import date

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST, require_GET

from .models import TransferRecord


# ─── Page View ────────────────────────────────────────────────────────────────

@login_required
def transfer_page(request):
    return render(request, 'transfer/transfer.html')


# ─── API: Get All Records ─────────────────────────────────────────────────────

@login_required
@require_GET
def api_get_records(request):
    records = TransferRecord.objects.all().order_by('date', 'created_at')
    data = [r.to_dict() for r in records]
    return JsonResponse({'success': True, 'records': data})


# ─── API: Save Record ─────────────────────────────────────────────────────────

@login_required
@require_POST
def api_save_record(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    rid = str(data.get('id') or data.get('record_id') or uuid.uuid4())
    try:
        obj = TransferRecord.objects.get(record_id=rid)
    except TransferRecord.DoesNotExist:
        obj = TransferRecord(record_id=rid)

    obj.customer = data.get('customer', '') or data.get('customer_name', '')
    obj.date = data.get('date') or str(date.today())
    obj.currency = data.get('currency', 'USD')
    obj.type = data.get('type', 'received')
    obj.amount = float(data.get('amount', 0) or 0)
    obj.rate = str(data.get('rate', '') or '')
    obj.paid_to = data.get('paidTo') or data.get('paid_to', '')
    obj.reference = data.get('reference', '')
    obj.notes = data.get('notes', '')
    obj.settlements = data.get('settlements', [])
    obj.save()

    return JsonResponse({'success': True, 'id': obj.record_id})


# ─── API: Update Record (for credit settlement edits) ─────────────────────────

@login_required
@require_POST
def api_update_record(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    rid = str(data.get('id', '') or data.get('record_id', ''))
    if not rid:
        return JsonResponse({'success': False, 'error': 'No record ID provided'}, status=400)

    try:
        obj = TransferRecord.objects.get(record_id=rid)
    except TransferRecord.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Not found'}, status=404)

    if 'customer' in data or 'customer_name' in data:
        obj.customer = data.get('customer', '') or data.get('customer_name', '')
    if 'date' in data:
        obj.date = data['date']
    if 'currency' in data:
        obj.currency = data['currency']
    if 'type' in data:
        obj.type = data['type']
    if 'amount' in data:
        obj.amount = float(data['amount'] or 0)
    if 'rate' in data:
        obj.rate = str(data['rate'] or '')
    if 'paidTo' in data or 'paid_to' in data:
        obj.paid_to = data.get('paidTo') or data.get('paid_to', '')
    if 'reference' in data:
        obj.reference = data['reference']
    if 'notes' in data:
        obj.notes = data['notes']
    if 'settlements' in data:
        obj.settlements = data['settlements']
    obj.save()

    return JsonResponse({'success': True})


# ─── API: Delete Record ───────────────────────────────────────────────────────

@login_required
@require_POST
def api_delete_record(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    rid = str(data.get('id', '') or data.get('record_id', ''))
    if not rid:
        return JsonResponse({'success': False, 'error': 'No record ID provided'}, status=400)

    TransferRecord.objects.filter(record_id=rid).delete()
    return JsonResponse({'success': True})


# ─── API: Delete All Records ──────────────────────────────────────────────────

@login_required
@require_POST
def api_delete_all(request):
    TransferRecord.objects.all().delete()
    return JsonResponse({'success': True})


# ─── API: Bulk Save (import/restore) ─────────────────────────────────────────

@login_required
@require_POST
def api_bulk_save(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    records = data.get('records', [])
    
    # FIX: Only delete and replace if records are provided
    if not records:
        return JsonResponse({'success': False, 'error': 'No records provided'}, status=400)
    
    TransferRecord.objects.all().delete()
    for item in records:
        rid = str(item.get('id') or item.get('record_id') or uuid.uuid4())
        obj = TransferRecord(record_id=rid)
        obj.customer = item.get('customer', '') or item.get('customer_name', '')
        obj.date = item.get('date') or str(date.today())
        obj.currency = item.get('currency', 'USD')
        obj.type = item.get('type', 'received')
        obj.amount = float(item.get('amount', 0) or 0)
        obj.rate = str(item.get('rate', '') or '')
        obj.paid_to = item.get('paidTo') or item.get('paid_to', '')
        obj.reference = item.get('reference', '')
        obj.notes = item.get('notes', '')
        obj.settlements = item.get('settlements', [])
        obj.save()
    return JsonResponse({'success': True, 'count': len(records)})