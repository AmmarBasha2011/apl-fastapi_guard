"""مولّد تلقائياً — مكتبة fastapi_guard لـ APL.

مكتبة guard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية guard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_GUARD_FUNCS = {
    "جوارد_ادابتيرس_ستارليت_جوارد_ريسبونس": "guard.adapters.StarletteGuardResponse",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريسبونس_اقرأ_بودي_بريفيكس": "guard.adapters.StarletteGuardResponse.read_body_prefix",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريكويست": "guard.adapters.StarletteGuardRequest",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_اقرأ_بودي_بريفيكس": "guard.adapters.StarletteGuardRequest.read_body_prefix",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_بودي": "guard.adapters.StarletteGuardRequest.body",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_هيديرس": "guard.adapters.StarletteGuardRequest.headers",
    "جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_ورل_ريبلاك_ستشيم": "guard.adapters.StarletteGuardRequest.url_replace_scheme",
    "جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري": "guard.adapters.StarletteResponseFactory",
    "جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري_إنشاء_ريديريكت_ريسبونس": "guard.adapters.StarletteResponseFactory.create_redirect_response",
    "جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري_إنشاء_ريسبونس": "guard.adapters.StarletteResponseFactory.create_response",
    "جوارد_ادابتيرس_وراب_استدعاء_التالي": "guard.adapters.wrap_call_next",
    "جوارد_ادابتيرس_ونوراب_ريسبونس": "guard.adapters.unwrap_response",
    "جوارد_اسجي_بور_ASGI_سيكوريتي_ميدليوار": "guard.asgi.PureASGISecurityMiddleware",
    "جوارد_ستاتوس_أضف_ستاتوس_راوت": "guard.status.add_status_route",
    "جوارد_ليفيسبان_جوارد_ستارتوب": "guard.lifespan.guard_startup",
    "جوارد_ليفيسبان_جوارد_ليفيسبان": "guard.lifespan.guard_lifespan",
    "جوارد_ليفيسبان_ماك_ليفيسبان": "guard.lifespan.make_lifespan",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار": "guard.middleware.SecurityMiddleware",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_إنشاء_خطأ_ريسبونس": "guard.middleware.SecurityMiddleware.create_error_response",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_جلب_ينيتياليزاتيون_ستاتوس": "guard.middleware.SecurityMiddleware.get_initialization_status",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_ديسباتش": "guard.middleware.SecurityMiddleware.dispatch",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_ريسيت": "guard.middleware.SecurityMiddleware.reset",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_ريفريش_كلاود_يب_رانجيس": "guard.middleware.SecurityMiddleware.refresh_cloud_ip_ranges",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_ضبط_مزخرف_هاندلير": "guard.middleware.SecurityMiddleware.set_decorator_handler",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_مارك_ينيتياليزيد": "guard.middleware.SecurityMiddleware.mark_initialized",
    "جوارد_ميدليوار_سيكوريتي_ميدليوار_ينيتياليز": "guard.middleware.SecurityMiddleware.initialize",
    "جوارد_ويبسوكيت_جوارد_ويبسوكيت": "guard.websocket.guard_websocket",
    "جوارد_ويبسوكيت_ماك_جوارد_ويبسوكيت": "guard.websocket.make_guard_websocket",
    "جوارد_ويبسوكيت_ويب_سوكيت_أغلق_ريسون": "guard.websocket.WebSocketCloseReason",
}

FASTAPI_GUARD_CONSTS = {
    "جوارد_ميدليوار_TYPE_تشيكينج": "guard.middleware.TYPE_CHECKING",
    "جوارد_ويبسوكيت_ونكنون_كلينت_يدينتيتي": "guard.websocket.UNKNOWN_CLIENT_IDENTITY",
}

IMPORT_MODULES = ['guard', 'guard.adapters', 'guard.asgi', 'guard.lifespan', 'guard.middleware', 'guard.status', 'guard.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:guard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_GUARD_HELP = [
    "# fastapi_guard - مكتبة guard للغة APL",
]

_FASTAPI_GUARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_guard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_GUARD_CONSTS:
        return FASTAPI_GUARD_CONSTS[word]
    if word in FASTAPI_GUARD_FUNCS:
        return FASTAPI_GUARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_GUARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_GUARD_TOKEN.sub(_fastapi_guard_replace, text)
