"""مولّد تلقائياً — مكتبة fastapi_csrf_protect لـ APL.

مكتبة fastapi_csrf_protect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_csrf_protect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_CSRF_PROTECT_FUNCS = {
    "فاستابي_كسرف_بروتيكت_حمّل_إعداد_حمّل_إعداد": "fastapi_csrf_protect.load_config.LoadConfig",
    "فاستابي_كسرف_بروتيكت_حمّل_إعداد_حمّل_إعداد_فاليدات_توكين_مفتاح": "fastapi_csrf_protect.load_config.LoadConfig.validate_token_key",
    "فاستابي_كسرف_بروتيكت_حمّل_إعداد_حمّل_إعداد_فاليدات_كوكي_ساميسيت_لاشيء_سيكور": "fastapi_csrf_protect.load_config.LoadConfig.validate_cookie_samesite_none_secure",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_حمّل_إعداد_حمّل_إعداد": "fastapi_csrf_protect.flexible.load_config.LoadConfig",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_حمّل_إعداد_حمّل_إعداد_فاليدات_كوكي_ساميسيت_لاشيء_سيكور": "fastapi_csrf_protect.flexible.load_config.LoadConfig.validate_cookie_samesite_none_secure",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كسرف_إعداد_كسرف_إعداد": "fastapi_csrf_protect.flexible.csrf_config.CsrfConfig",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كسرف_إعداد_كسرف_إعداد_حمّل_إعداد": "fastapi_csrf_protect.flexible.csrf_config.CsrfConfig.load_config",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت": "fastapi_csrf_protect.flexible.core.CsrfProtect",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_جلب_كسرف_فروم_بودي": "fastapi_csrf_protect.flexible.core.CsrfProtect.get_csrf_from_body",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_جلب_كسرف_فروم_هيديرس": "fastapi_csrf_protect.flexible.core.CsrfProtect.get_csrf_from_headers",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_جينيرات_كسرف_توكينس": "fastapi_csrf_protect.flexible.core.CsrfProtect.generate_csrf_tokens",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_ضبط_كسرف_كوكي": "fastapi_csrf_protect.flexible.core.CsrfProtect.set_csrf_cookie",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_فاليدات_كسرف": "fastapi_csrf_protect.flexible.core.CsrfProtect.validate_csrf",
    "فاستابي_كسرف_بروتيكت_فليكسيبل_كور_كسرف_بروتيكت_ونسيت_كسرف_كوكي": "fastapi_csrf_protect.flexible.core.CsrfProtect.unset_csrf_cookie",
    "فاستابي_كسرف_بروتيكت_كسرف_إعداد_كسرف_إعداد": "fastapi_csrf_protect.csrf_config.CsrfConfig",
    "فاستابي_كسرف_بروتيكت_كسرف_إعداد_كسرف_إعداد_حمّل_إعداد": "fastapi_csrf_protect.csrf_config.CsrfConfig.load_config",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت": "fastapi_csrf_protect.core.CsrfProtect",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_جلب_كسرف_فروم_بودي": "fastapi_csrf_protect.core.CsrfProtect.get_csrf_from_body",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_جلب_كسرف_فروم_هيديرس": "fastapi_csrf_protect.core.CsrfProtect.get_csrf_from_headers",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_جينيرات_كسرف_توكينس": "fastapi_csrf_protect.core.CsrfProtect.generate_csrf_tokens",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_ضبط_كسرف_كوكي": "fastapi_csrf_protect.core.CsrfProtect.set_csrf_cookie",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_فاليدات_كسرف": "fastapi_csrf_protect.core.CsrfProtect.validate_csrf",
    "فاستابي_كسرف_بروتيكت_كور_كسرف_بروتيكت_ونسيت_كسرف_كوكي": "fastapi_csrf_protect.core.CsrfProtect.unset_csrf_cookie",
    "فاستابي_كسرف_بروتيكت_يكسيبتيونس_توكين_فاليداتيون_خطأ": "fastapi_csrf_protect.exceptions.TokenValidationError",
    "فاستابي_كسرف_بروتيكت_يكسيبتيونس_كسرف_بروتيكت_خطأ": "fastapi_csrf_protect.exceptions.CsrfProtectError",
    "فاستابي_كسرف_بروتيكت_يكسيبتيونس_ميسينج_توكين_خطأ": "fastapi_csrf_protect.exceptions.MissingTokenError",
    "فاستابي_كسرف_بروتيكت_يكسيبتيونس_ينفاليد_هيدير_خطأ": "fastapi_csrf_protect.exceptions.InvalidHeaderError",
}

FASTAPI_CSRF_PROTECT_CONSTS = {
}

IMPORT_MODULES = ['fastapi_csrf_protect', 'fastapi_csrf_protect.core', 'fastapi_csrf_protect.csrf_config', 'fastapi_csrf_protect.exceptions', 'fastapi_csrf_protect.flexible.core', 'fastapi_csrf_protect.flexible.csrf_config', 'fastapi_csrf_protect.flexible.load_config', 'fastapi_csrf_protect.load_config']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_csrf_protect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_CSRF_PROTECT_HELP = [
    "# fastapi_csrf_protect - مكتبة fastapi_csrf_protect للغة APL",
]

_FASTAPI_CSRF_PROTECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_csrf_protect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_CSRF_PROTECT_CONSTS:
        return FASTAPI_CSRF_PROTECT_CONSTS[word]
    if word in FASTAPI_CSRF_PROTECT_FUNCS:
        return FASTAPI_CSRF_PROTECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_CSRF_PROTECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_CSRF_PROTECT_TOKEN.sub(_fastapi_csrf_protect_replace, text)
