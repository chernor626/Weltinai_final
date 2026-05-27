"""Bureau Control – Views (page + API)"""
import json
import os
import uuid
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse, FileResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET
from django.utils import translation

from .models import BureauSettings, TransferCode, DepotPayment, LedgerEntry, DailyClosing


def d(v, default=0):
    """Safe Decimal conversion."""
    try:
        return Decimal(str(v or default))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal(str(default))


def today_str():
    return date.today().isoformat()


def get_or_create_settings():
    obj, _ = BureauSettings.objects.get_or_create(pk=1)
    return obj


@login_required
def bureau_page(request):
    lang = request.COOKIES.get('django_language', 'en')
    if lang not in ('en', 'fr'):
        lang = 'en'
    translation.activate(lang)
    request.session['django_language'] = lang
    return render(request, 'bureau/bureau.html')


@login_required
@require_POST
def api_set_language(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    
    lang = data.get('language', 'en')
    if lang not in ('en', 'fr'):
        lang = 'en'
    
    translation.activate(lang)
    response = JsonResponse({'success': True})
    response.set_cookie('django_language', lang, max_age=31536000, path='/', samesite='Lax')
    return response


@login_required
@require_GET
def api_get_data(request):
    s = get_or_create_settings()
    codes = list(TransferCode.objects.all().values(
        'record_id', 'date', 'code', 'sender', 'sender_phone', 'receiver',
        'receiver_phone', 'amount', 'currency', 'rate', 'usd_value', 'channel',
        'payout', 'charge', 'staff', 'note', 'message', 'status'
    ))
    depot = list(DepotPayment.objects.all().values(
        'record_id', 'date_code', 'date_paid', 'amount', 'code', 'rate',
        'type', 'usd_out', 'rmb_out', 'digital_out', 'party', 'note', 'status'
    ))
    ledger = list(LedgerEntry.objects.all().values(
        'record_id', 'date', 'type', 'ref', 'party', 'receiver', 'mode',
        'rate', 'usd_in', 'rmb_in', 'digital_in', 'usd_out', 'rmb_out',
        'digital_out', 'note'
    ))
    closings = list(DailyClosing.objects.all().values(
        'record_id', 'date', 'physical_usd', 'physical_rmb', 'physical_digital',
        'expected_usd', 'expected_rmb', 'expected_digital',
        'diff_usd', 'diff_rmb', 'diff_digital', 'note'
    ))

    def fix(lst):
        result = []
        for row in lst:
            fixed = {}
            for k, v in row.items():
                if isinstance(v, Decimal):
                    fixed[k] = float(v)
                elif hasattr(v, 'isoformat'):
                    fixed[k] = v.isoformat()
                else:
                    fixed[k] = v
            result.append(fixed)
        return result

    return JsonResponse({
        'success': True,
        'settings': {
            'usd': float(s.usd),
            'rmb': float(s.rmb),
            'digital': float(s.digital),
            'seq': s.seq,
        },
        'codes': fix(codes),
        'depot': fix(depot),
        'ledger': fix(ledger),
        'closings': fix(closings),
    })


@login_required
@require_POST
def api_save_data(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    s = get_or_create_settings()
    sv = data.get('settings', {})
    if sv:
        s.usd = d(sv.get('usd', 0))
        s.rmb = d(sv.get('rmb', 0))
        s.digital = d(sv.get('digital', 0))
        s.seq = int(sv.get('seq', 9915) or 9915)
        s.save()

    def upsert_codes(items):
        if not items:
            return
        existing = {c.record_id: c for c in TransferCode.objects.all()}
        incoming_ids = set()
        for item in items:
            rid = str(item.get('id') or item.get('record_id') or '')
            if not rid:
                rid = str(uuid.uuid4())
            incoming_ids.add(rid)
            obj = existing.get(rid) or TransferCode(record_id=rid)
            obj.date = item.get('date') or today_str()
            obj.code = item.get('code', '')
            obj.sender = item.get('sender', '')
            obj.sender_phone = item.get('senderPhone') or item.get('sender_phone', '')
            obj.receiver = item.get('receiver', '')
            obj.receiver_phone = item.get('receiverPhone') or item.get('receiver_phone', '')
            obj.amount = d(item.get('amount', 0))
            obj.currency = item.get('currency', 'RMB ¥')
            obj.rate = d(item.get('rate', 0))
            obj.usd_value = d(item.get('usdValue') or item.get('usd_value', 0))
            obj.channel = item.get('channel', '')
            obj.payout = item.get('payout', '')
            obj.charge = d(item.get('charge', 0))
            obj.staff = item.get('staff', '')
            obj.note = item.get('note', '')
            obj.message = item.get('message', '')
            obj.status = item.get('status', 'ISSUED')
            obj.save()
        if incoming_ids:
            TransferCode.objects.exclude(record_id__in=incoming_ids).delete()

    def upsert_depot(items):
        if not items:
            return
        existing = {c.record_id: c for c in DepotPayment.objects.all()}
        incoming_ids = set()
        for item in items:
            rid = str(item.get('id') or item.get('record_id') or '')
            if not rid:
                rid = str(uuid.uuid4())
            incoming_ids.add(rid)
            obj = existing.get(rid) or DepotPayment(record_id=rid)
            obj.date_code = item.get('dateCode') or item.get('date_code', '')
            obj.date_paid = item.get('datePaid') or item.get('date_paid') or today_str()
            obj.amount = d(item.get('amount', 0))
            obj.code = item.get('code', '')
            obj.rate = d(item.get('rate', 0))
            obj.type = item.get('type', 'USD CASH')
            obj.usd_out = d(item.get('usdOut') or item.get('usd_out', 0))
            obj.rmb_out = d(item.get('rmbOut') or item.get('rmb_out', 0))
            obj.digital_out = d(item.get('digitalOut') or item.get('digital_out', 0))
            obj.party = item.get('party', '')
            obj.note = item.get('note', '')
            obj.status = item.get('status', 'PAID')
            obj.save()
        if incoming_ids:
            DepotPayment.objects.exclude(record_id__in=incoming_ids).delete()

    def upsert_ledger(items):
        if not items:
            return
        existing = {c.record_id: c for c in LedgerEntry.objects.all()}
        incoming_ids = set()
        for item in items:
            rid = str(item.get('id') or item.get('record_id') or '')
            if not rid:
                rid = str(uuid.uuid4())
            incoming_ids.add(rid)
            obj = existing.get(rid) or LedgerEntry(record_id=rid)
            obj.date = item.get('date') or today_str()
            obj.type = item.get('type', '')
            obj.ref = item.get('ref', '')
            obj.party = item.get('party', '')
            obj.receiver = item.get('receiver', '')
            obj.mode = item.get('mode', '')
            obj.rate = d(item.get('rate', 0))
            obj.usd_in = d(item.get('usdIn') or item.get('usd_in', 0))
            obj.rmb_in = d(item.get('rmbIn') or item.get('rmb_in', 0))
            obj.digital_in = d(item.get('digitalIn') or item.get('digital_in', 0))
            obj.usd_out = d(item.get('usdOut') or item.get('usd_out', 0))
            obj.rmb_out = d(item.get('rmbOut') or item.get('rmb_out', 0))
            obj.digital_out = d(item.get('digitalOut') or item.get('digital_out', 0))
            obj.note = item.get('note', '')
            obj.save()
        if incoming_ids:
            LedgerEntry.objects.exclude(record_id__in=incoming_ids).delete()

    def upsert_closings(items):
        if not items:
            return
        existing = {c.record_id: c for c in DailyClosing.objects.all()}
        incoming_ids = set()
        for item in items:
            rid = str(item.get('id') or item.get('record_id') or '')
            if not rid:
                rid = str(uuid.uuid4())
            incoming_ids.add(rid)
            obj = existing.get(rid) or DailyClosing(record_id=rid)
            obj.date = item.get('date') or today_str()
            obj.physical_usd = d(item.get('physicalUsd') or item.get('physical_usd', 0))
            obj.physical_rmb = d(item.get('physicalRmb') or item.get('physical_rmb', 0))
            obj.physical_digital = d(item.get('physicalDigital') or item.get('physical_digital', 0))
            obj.expected_usd = d(item.get('expectedUsd') or item.get('expected_usd', 0))
            obj.expected_rmb = d(item.get('expectedRmb') or item.get('expected_rmb', 0))
            obj.expected_digital = d(item.get('expectedDigital') or item.get('expected_digital', 0))
            obj.diff_usd = d(item.get('diffUsd') or item.get('diff_usd', 0))
            obj.diff_rmb = d(item.get('diffRmb') or item.get('diff_rmb', 0))
            obj.diff_digital = d(item.get('diffDigital') or item.get('diff_digital', 0))
            obj.note = item.get('note', '')
            obj.save()
        if incoming_ids:
            DailyClosing.objects.exclude(record_id__in=incoming_ids).delete()

    codes_data = data.get('codes', [])
    depot_data = data.get('depot', [])
    ledger_data = data.get('ledger', [])
    closings_data = data.get('closings', [])

    upsert_codes(codes_data)
    upsert_depot(depot_data)
    upsert_ledger(ledger_data)
    upsert_closings(closings_data)

    return JsonResponse({'success': True})


@login_required
@require_POST
def api_delete_record(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    pin = data.get('pin', '')
    if pin != getattr(settings, 'DELETE_PIN', '656472'):
        return JsonResponse({'success': False, 'error': 'Wrong PIN'}, status=403)

    kind = data.get('type', '')
    rid = str(data.get('id', ''))

    if kind == 'ledger':
        LedgerEntry.objects.filter(record_id=rid).delete()
    elif kind == 'depot':
        try:
            row = DepotPayment.objects.get(record_id=rid)
            LedgerEntry.objects.filter(
                type='DEPOT CODE SETTLED', ref=row.code,
                date=row.date_paid, usd_out=row.usd_out,
                rmb_out=row.rmb_out, digital_out=row.digital_out
            ).delete()
            row.delete()
        except DepotPayment.DoesNotExist:
            pass
    elif kind == 'code':
        try:
            row = TransferCode.objects.get(record_id=rid)
            LedgerEntry.objects.filter(
                type='TRANSFER FUNDS RECEIVED', ref=row.code
            ).delete()
            row.delete()
        except TransferCode.DoesNotExist:
            pass
    elif kind == 'closing':
        DailyClosing.objects.filter(record_id=rid).delete()

    return JsonResponse({'success': True})


@login_required
@require_GET
def api_backup_status(request):
    backup_dir = os.path.join(settings.MEDIA_ROOT, 'backups')
    bureau_path = os.path.join(backup_dir, 'bureau_backup.json')
    transfer_path = os.path.join(backup_dir, 'transfer_backup.json')

    def file_info(path):
        if os.path.exists(path):
            stat = os.stat(path)
            return {
                'exists': True,
                'last': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M'),
                'size_mb': round(stat.st_size / 1024 / 1024, 2),
            }
        return {'exists': False, 'last': '', 'size_mb': 0}

    bi = file_info(bureau_path)
    ti = file_info(transfer_path)
    return JsonResponse({
        'success': True,
        'status': {
            'bureau_backup_exists': bi['exists'],
            'bureau_backup_last': bi['last'],
            'bureau_backup_size_mb': bi['size_mb'],
            'transfer_backup_exists': ti['exists'],
            'transfer_backup_last': ti['last'],
            'transfer_backup_size_mb': ti['size_mb'],
        }
    })


@login_required
@require_GET
def api_download_backup(request, system):
    backup_dir = os.path.join(settings.MEDIA_ROOT, 'backups')
    os.makedirs(backup_dir, exist_ok=True)

    if system == 'bureau':
        s = get_or_create_settings()
        data = {
            'settings': {'usd': float(s.usd), 'rmb': float(s.rmb), 'digital': float(s.digital), 'seq': s.seq},
            'codes': list(TransferCode.objects.values()),
            'depot': list(DepotPayment.objects.values()),
            'ledger': list(LedgerEntry.objects.values()),
            'closings': list(DailyClosing.objects.values()),
        }
        fname = 'bureau_backup.json'
    else:
        from transfer.models import TransferRecord
        data = {'records': list(TransferRecord.objects.values())}
        fname = 'transfer_backup.json'

    def default_serial(obj):
        if isinstance(obj, Decimal):
            return float(obj)
        if hasattr(obj, 'isoformat'):
            return obj.isoformat()
        return str(obj)

    content = json.dumps(data, default=default_serial, ensure_ascii=False, indent=2)
    path = os.path.join(backup_dir, fname)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

    response = HttpResponse(content, content_type='application/json')
    response['Content-Disposition'] = f'attachment; filename="{fname}"'
    return response


@login_required
@require_POST
def api_delete_backup(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False}, status=400)

    pin = data.get('pin', '')
    if pin != getattr(settings, 'BACKUP_DELETE_PIN', '656473'):
        return JsonResponse({'success': False, 'error': 'Wrong PIN'}, status=403)

    backup_dir = os.path.join(settings.MEDIA_ROOT, 'backups')
    for fname in ['bureau_backup.json', 'transfer_backup.json']:
        path = os.path.join(backup_dir, fname)
        if os.path.exists(path):
            os.remove(path)
    return JsonResponse({'success': True})












@login_required
@require_POST
def api_restore_backup(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

    # Restore settings
    s = get_or_create_settings()
    sv = data.get('settings', {})
    if sv:
        s.usd = d(sv.get('usd', 0))
        s.rmb = d(sv.get('rmb', 0))
        s.digital = d(sv.get('digital', 0))
        s.seq = int(sv.get('seq', 9915) or 9915)
        s.save()

    # Delete existing records
    TransferCode.objects.all().delete()
    DepotPayment.objects.all().delete()
    LedgerEntry.objects.all().delete()
    DailyClosing.objects.all().delete()

    # Restore codes
    for item in data.get('codes', []):
        rid = str(item.get('record_id') or uuid.uuid4())
        obj = TransferCode(record_id=rid)
        obj.date = item.get('date', str(date.today()))
        obj.code = item.get('code', '')
        obj.sender = item.get('sender', '')
        obj.sender_phone = item.get('sender_phone', '')
        obj.receiver = item.get('receiver', '')
        obj.receiver_phone = item.get('receiver_phone', '')
        obj.amount = d(item.get('amount', 0))
        obj.currency = item.get('currency', 'RMB ¥')
        obj.rate = d(item.get('rate', 0))
        obj.usd_value = d(item.get('usd_value', 0))
        obj.channel = item.get('channel', '')
        obj.payout = item.get('payout', '')
        obj.charge = d(item.get('charge', 0))
        obj.staff = item.get('staff', '')
        obj.note = item.get('note', '')
        obj.message = item.get('message', '')
        obj.status = item.get('status', 'ISSUED')
        obj.save()

    # Restore depot payments
    for item in data.get('depot', []):
        rid = str(item.get('record_id') or uuid.uuid4())
        obj = DepotPayment(record_id=rid)
        obj.date_code = item.get('date_code', '')
        obj.date_paid = item.get('date_paid', str(date.today()))
        obj.amount = d(item.get('amount', 0))
        obj.code = item.get('code', '')
        obj.rate = d(item.get('rate', 0))
        obj.type = item.get('type', 'USD CASH')
        obj.usd_out = d(item.get('usd_out', 0))
        obj.rmb_out = d(item.get('rmb_out', 0))
        obj.digital_out = d(item.get('digital_out', 0))
        obj.party = item.get('party', '')
        obj.note = item.get('note', '')
        obj.status = item.get('status', 'PAID')
        obj.save()

    # Restore ledger entries
    for item in data.get('ledger', []):
        rid = str(item.get('record_id') or uuid.uuid4())
        obj = LedgerEntry(record_id=rid)
        obj.date = item.get('date', str(date.today()))
        obj.type = item.get('type', '')
        obj.ref = item.get('ref', '')
        obj.party = item.get('party', '')
        obj.receiver = item.get('receiver', '')
        obj.mode = item.get('mode', '')
        obj.rate = d(item.get('rate', 0))
        obj.usd_in = d(item.get('usd_in', 0))
        obj.rmb_in = d(item.get('rmb_in', 0))
        obj.digital_in = d(item.get('digital_in', 0))
        obj.usd_out = d(item.get('usd_out', 0))
        obj.rmb_out = d(item.get('rmb_out', 0))
        obj.digital_out = d(item.get('digital_out', 0))
        obj.note = item.get('note', '')
        obj.save()

    # Restore closings
    for item in data.get('closings', []):
        rid = str(item.get('record_id') or uuid.uuid4())
        obj = DailyClosing(record_id=rid)
        obj.date = item.get('date', str(date.today()))
        obj.physical_usd = d(item.get('physical_usd', 0))
        obj.physical_rmb = d(item.get('physical_rmb', 0))
        obj.physical_digital = d(item.get('physical_digital', 0))
        obj.expected_usd = d(item.get('expected_usd', 0))
        obj.expected_rmb = d(item.get('expected_rmb', 0))
        obj.expected_digital = d(item.get('expected_digital', 0))
        obj.diff_usd = d(item.get('diff_usd', 0))
        obj.diff_rmb = d(item.get('diff_rmb', 0))
        obj.diff_digital = d(item.get('diff_digital', 0))
        obj.note = item.get('note', '')
        obj.save()

    return JsonResponse({'success': True})