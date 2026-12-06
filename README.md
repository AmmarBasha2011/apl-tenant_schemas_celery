# مكتبة tenant_schemas_celery للغة APL

مكتبة tenant_schemas_celery للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tenant_schemas_celery`.

## التثبيت

```
عمار مكتبة تحميل tenant_schemas_celery
```

أو من داخل مشروعك:

```apl
استورد tenant_schemas_celery
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tenant_schemas_celery`، فلازم تكون متسطبة:

```
pip install tenant-schemas-celery
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 22، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تينانت_ستشيماس_سيليري_اب_تيست_تيست_سيليري_اب_شاولد_الو_وفيريدينج_تاسك_كلس_اس_نص` | `tenant_schemas_celery.app_test.test_celery_app_should_allow_overriding_task_cls_as_string` | دالة |
| `تينانت_ستشيماس_سيليري_اب_تيست_تيست_سيليري_اب_شاولد_الو_وفيريدينج_تاسك_كلس_اس_وبجيكت` | `tenant_schemas_celery.app_test.test_celery_app_should_allow_overriding_task_cls_as_object` | دالة |
| `تينانت_ستشيماس_سيليري_اب_تيست_دومي_تاسك` | `tenant_schemas_celery.app_test.DummyTask` | دالة |
| `تينانت_ستشيماس_سيليري_اب_جلب_ستشيما_اسم_فروم_تاسك` | `tenant_schemas_celery.app.get_schema_name_from_task` | دالة |
| `تينانت_ستشيماس_سيليري_اب_ريستور_ستشيما` | `tenant_schemas_celery.app.restore_schema` | دالة |
| `تينانت_ستشيماس_سيليري_اب_سويتش_ستشيما` | `tenant_schemas_celery.app.switch_schema` | دالة |
| `تينانت_ستشيماس_سيليري_اب_سيليري_اب` | `tenant_schemas_celery.app.CeleryApp` | دالة |
| `تينانت_ستشيماس_سيليري_اب_سيليري_اب_إنشاء_تاسك_كلس` | `tenant_schemas_celery.app.CeleryApp.create_task_cls` | دالة |
| `تينانت_ستشيماس_سيليري_اب_سيليري_اب_سيند_تاسك` | `tenant_schemas_celery.app.CeleryApp.send_task` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك` | `tenant_schemas_celery.task.TenantTask` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_ابلي` | `tenant_schemas_celery.task.TenantTask.apply` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_تينانت_ذاكرة_مؤقتة` | `tenant_schemas_celery.task.TenantTask.tenant_cache` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_جلب_تينانت_داتاباسيس` | `tenant_schemas_celery.task.TenantTask.get_tenant_databases` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_جلب_تينانت_فور_ستشيما` | `tenant_schemas_celery.task.TenantTask.get_tenant_for_schema` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_شاريد_تينانت_ذاكرة_مؤقتة` | `tenant_schemas_celery.task.SharedTenantCache` | دالة |
| `تينانت_ستشيماس_سيليري_تاسك_هيديرس_ويث_ستشيما` | `tenant_schemas_celery.task.headers_with_schema` | دالة |
| `تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد` | `tenant_schemas_celery.test_app.CeleryConfig` | دالة |
| `تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة` | `tenant_schemas_celery.cache.SimpleCache` | دالة |
| `تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_جلب` | `tenant_schemas_celery.cache.SimpleCache.get` | دالة |
| `تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_ضبط` | `tenant_schemas_celery.cache.SimpleCache.set` | دالة |
| `تينانت_ستشيماس_سيليري_ريجيستري_تينانت_تاسك_ريجيستري` | `tenant_schemas_celery.registry.TenantTaskRegistry` | دالة |
| `تينانت_ستشيماس_سيليري_ريجيستري_تينانت_تاسك_ريجيستري_ريجيستير` | `tenant_schemas_celery.registry.TenantTaskRegistry.register` | دالة |
| `تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_بروكير_URL` | `tenant_schemas_celery.test_app.CeleryConfig.BROKER_URL` | ثابت |
| `تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_دائماً_EAGER` | `tenant_schemas_celery.test_app.CeleryConfig.CELERY_ALWAYS_EAGER` | ثابت |
| `تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_نتيجة_باكيند` | `tenant_schemas_celery.test_app.CeleryConfig.CELERY_RESULT_BACKEND` | ثابت |
| `تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_نتيجة_بيرسيستينت` | `tenant_schemas_celery.test_app.CeleryConfig.CELERY_RESULT_PERSISTENT` | ثابت |
