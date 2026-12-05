"""مولّد تلقائياً — مكتبة django_registration لـ APL.

مكتبة django_registration للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_registration، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REGISTRATION_FUNCS = {
    "دجانجو_ريجيستراتيون_فاليداتورس_HTML_5_يميل_فاليداتور": "django_registration.validators.HTML5EmailValidator",
    "دجانجو_ريجيستراتيون_فاليداتورس_HTML_5_يميل_فاليداتور_ديكونستروكت": "django_registration.validators.HTML5EmailValidator.deconstruct",
    "دجانجو_ريجيستراتيون_فاليداتورس_ريسيرفيد_اسم_فاليداتور": "django_registration.validators.ReservedNameValidator",
    "دجانجو_ريجيستراتيون_فاليداتورس_ريسيرفيد_اسم_فاليداتور_ديكونستروكت": "django_registration.validators.ReservedNameValidator.deconstruct",
    "دجانجو_ريجيستراتيون_فاليداتورس_فاليدات_كونفوسابليس": "django_registration.validators.validate_confusables",
    "دجانجو_ريجيستراتيون_فاليداتورس_فاليدات_كونفوسابليس_يميل": "django_registration.validators.validate_confusables_email",
    "دجانجو_ريجيستراتيون_فاليداتورس_كاس_ينسينسيتيف_فريد": "django_registration.validators.CaseInsensitiveUnique",
    "دجانجو_ريجيستراتيون_فاليداتورس_كاس_ينسينسيتيف_فريد_ديكونستروكت": "django_registration.validators.CaseInsensitiveUnique.deconstruct",
    "دجانجو_ريجيستراتيون_يكسيبتيونس_اكتيفاتيون_خطأ": "django_registration.exceptions.ActivationError",
    "دجانجو_ريجيستراتيون_يكسيبتيونس_ريجيستراتيون_خطأ": "django_registration.exceptions.RegistrationError",
}

DJANGO_REGISTRATION_CONSTS = {
    "دجانجو_ريجيستراتيون_فاليداتورس_HTML5_EMAIL_RE": "django_registration.validators.HTML5_EMAIL_RE",
}

IMPORT_MODULES = ['django_registration', 'django_registration.exceptions', 'django_registration.validators']
IMPORT_CHECK = r"(?<![\w.])(?:django_registration)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REGISTRATION_HELP = [
    "# django_registration - مكتبة django_registration للغة APL",
]

_DJANGO_REGISTRATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_registration_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REGISTRATION_CONSTS:
        return DJANGO_REGISTRATION_CONSTS[word]
    if word in DJANGO_REGISTRATION_FUNCS:
        return DJANGO_REGISTRATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REGISTRATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REGISTRATION_TOKEN.sub(_django_registration_replace, text)
