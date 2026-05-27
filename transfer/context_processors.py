"""
Weltinai Transfer System – Context Processors
"""
import json
from django.utils import translation
from transfer.translations import get_translations


def transfer_translations_json(request):
    lang = request.COOKIES.get('django_language', 'en')
    if lang not in ('en', 'fr'):
        lang = 'en'
    
    translation.activate(lang)
    trans = get_translations(lang)

    return {
        'T_transfer': trans,
        'translations_transfer': json.dumps(trans, ensure_ascii=False),
    }