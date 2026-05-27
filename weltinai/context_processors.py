"""
Weltinai Financial Systems – Context Processors
"""
import json
from django.utils import translation
from bureau.translations import get_translations # type: ignore


def translations_json(request):
    lang = request.COOKIES.get('django_language', 'en')
    if lang not in ('en', 'fr'):
        lang = 'en'
    
    translation.activate(lang)
    trans = get_translations(lang)

    return {
        'current_lang': lang,
        'translations': json.dumps(trans, ensure_ascii=False),
        'T': trans,
    }