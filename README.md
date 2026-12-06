# مكتبة fastapi_guard للغة APL

مكتبة guard للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `guard`.

## التثبيت

```
عمار مكتبة تحميل fastapi_guard
```

أو من داخل مشروعك:

```apl
استورد guard
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `guard`، فلازم تكون متسطبة:

```
pip install fastapi_guard
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوارد_ادابتيرس_ستارليت_جوارد_ريسبونس` | `guard.adapters.StarletteGuardResponse` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريسبونس_اقرأ_بودي_بريفيكس` | `guard.adapters.StarletteGuardResponse.read_body_prefix` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريكويست` | `guard.adapters.StarletteGuardRequest` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_اقرأ_بودي_بريفيكس` | `guard.adapters.StarletteGuardRequest.read_body_prefix` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_بودي` | `guard.adapters.StarletteGuardRequest.body` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_هيديرس` | `guard.adapters.StarletteGuardRequest.headers` | دالة |
| `جوارد_ادابتيرس_ستارليت_جوارد_ريكويست_ورل_ريبلاك_ستشيم` | `guard.adapters.StarletteGuardRequest.url_replace_scheme` | دالة |
| `جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري` | `guard.adapters.StarletteResponseFactory` | دالة |
| `جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري_إنشاء_ريديريكت_ريسبونس` | `guard.adapters.StarletteResponseFactory.create_redirect_response` | دالة |
| `جوارد_ادابتيرس_ستارليت_ريسبونس_فاكتوري_إنشاء_ريسبونس` | `guard.adapters.StarletteResponseFactory.create_response` | دالة |
| `جوارد_ادابتيرس_وراب_استدعاء_التالي` | `guard.adapters.wrap_call_next` | دالة |
| `جوارد_ادابتيرس_ونوراب_ريسبونس` | `guard.adapters.unwrap_response` | دالة |
| `جوارد_اسجي_بور_ASGI_سيكوريتي_ميدليوار` | `guard.asgi.PureASGISecurityMiddleware` | دالة |
| `جوارد_ستاتوس_أضف_ستاتوس_راوت` | `guard.status.add_status_route` | دالة |
| `جوارد_ليفيسبان_جوارد_ستارتوب` | `guard.lifespan.guard_startup` | دالة |
| `جوارد_ليفيسبان_جوارد_ليفيسبان` | `guard.lifespan.guard_lifespan` | دالة |
| `جوارد_ليفيسبان_ماك_ليفيسبان` | `guard.lifespan.make_lifespan` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار` | `guard.middleware.SecurityMiddleware` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_إنشاء_خطأ_ريسبونس` | `guard.middleware.SecurityMiddleware.create_error_response` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_جلب_ينيتياليزاتيون_ستاتوس` | `guard.middleware.SecurityMiddleware.get_initialization_status` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_ديسباتش` | `guard.middleware.SecurityMiddleware.dispatch` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_ريسيت` | `guard.middleware.SecurityMiddleware.reset` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_ريفريش_كلاود_يب_رانجيس` | `guard.middleware.SecurityMiddleware.refresh_cloud_ip_ranges` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_ضبط_مزخرف_هاندلير` | `guard.middleware.SecurityMiddleware.set_decorator_handler` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_مارك_ينيتياليزيد` | `guard.middleware.SecurityMiddleware.mark_initialized` | دالة |
| `جوارد_ميدليوار_سيكوريتي_ميدليوار_ينيتياليز` | `guard.middleware.SecurityMiddleware.initialize` | دالة |
| `جوارد_ويبسوكيت_جوارد_ويبسوكيت` | `guard.websocket.guard_websocket` | دالة |
| `جوارد_ويبسوكيت_ماك_جوارد_ويبسوكيت` | `guard.websocket.make_guard_websocket` | دالة |
| `جوارد_ويبسوكيت_ويب_سوكيت_أغلق_ريسون` | `guard.websocket.WebSocketCloseReason` | دالة |
| `جوارد_ميدليوار_TYPE_تشيكينج` | `guard.middleware.TYPE_CHECKING` | ثابت |
| `جوارد_ويبسوكيت_ونكنون_كلينت_يدينتيتي` | `guard.websocket.UNKNOWN_CLIENT_IDENTITY` | ثابت |
