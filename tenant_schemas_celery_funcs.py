"""مولّد تلقائياً — مكتبة tenant_schemas_celery لـ APL.

مكتبة tenant_schemas_celery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tenant_schemas_celery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TENANT_SCHEMAS_CELERY_FUNCS = {
    "تينانت_ستشيماس_سيليري_اب_تيست_تيست_سيليري_اب_شاولد_الو_وفيريدينج_تاسك_كلس_اس_نص": "tenant_schemas_celery.app_test.test_celery_app_should_allow_overriding_task_cls_as_string",
    "تينانت_ستشيماس_سيليري_اب_تيست_تيست_سيليري_اب_شاولد_الو_وفيريدينج_تاسك_كلس_اس_وبجيكت": "tenant_schemas_celery.app_test.test_celery_app_should_allow_overriding_task_cls_as_object",
    "تينانت_ستشيماس_سيليري_اب_تيست_دومي_تاسك": "tenant_schemas_celery.app_test.DummyTask",
    "تينانت_ستشيماس_سيليري_اب_جلب_ستشيما_اسم_فروم_تاسك": "tenant_schemas_celery.app.get_schema_name_from_task",
    "تينانت_ستشيماس_سيليري_اب_ريستور_ستشيما": "tenant_schemas_celery.app.restore_schema",
    "تينانت_ستشيماس_سيليري_اب_سويتش_ستشيما": "tenant_schemas_celery.app.switch_schema",
    "تينانت_ستشيماس_سيليري_اب_سيليري_اب": "tenant_schemas_celery.app.CeleryApp",
    "تينانت_ستشيماس_سيليري_اب_سيليري_اب_إنشاء_تاسك_كلس": "tenant_schemas_celery.app.CeleryApp.create_task_cls",
    "تينانت_ستشيماس_سيليري_اب_سيليري_اب_سيند_تاسك": "tenant_schemas_celery.app.CeleryApp.send_task",
    "تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك": "tenant_schemas_celery.task.TenantTask",
    "تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_ابلي": "tenant_schemas_celery.task.TenantTask.apply",
    "تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_تينانت_ذاكرة_مؤقتة": "tenant_schemas_celery.task.TenantTask.tenant_cache",
    "تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_جلب_تينانت_داتاباسيس": "tenant_schemas_celery.task.TenantTask.get_tenant_databases",
    "تينانت_ستشيماس_سيليري_تاسك_تينانت_تاسك_جلب_تينانت_فور_ستشيما": "tenant_schemas_celery.task.TenantTask.get_tenant_for_schema",
    "تينانت_ستشيماس_سيليري_تاسك_شاريد_تينانت_ذاكرة_مؤقتة": "tenant_schemas_celery.task.SharedTenantCache",
    "تينانت_ستشيماس_سيليري_تاسك_هيديرس_ويث_ستشيما": "tenant_schemas_celery.task.headers_with_schema",
    "تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد": "tenant_schemas_celery.test_app.CeleryConfig",
    "تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة": "tenant_schemas_celery.cache.SimpleCache",
    "تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_جلب": "tenant_schemas_celery.cache.SimpleCache.get",
    "تينانت_ستشيماس_سيليري_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_ضبط": "tenant_schemas_celery.cache.SimpleCache.set",
    "تينانت_ستشيماس_سيليري_ريجيستري_تينانت_تاسك_ريجيستري": "tenant_schemas_celery.registry.TenantTaskRegistry",
    "تينانت_ستشيماس_سيليري_ريجيستري_تينانت_تاسك_ريجيستري_ريجيستير": "tenant_schemas_celery.registry.TenantTaskRegistry.register",
}

TENANT_SCHEMAS_CELERY_CONSTS = {
    "تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_بروكير_URL": "tenant_schemas_celery.test_app.CeleryConfig.BROKER_URL",
    "تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_دائماً_EAGER": "tenant_schemas_celery.test_app.CeleryConfig.CELERY_ALWAYS_EAGER",
    "تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_نتيجة_باكيند": "tenant_schemas_celery.test_app.CeleryConfig.CELERY_RESULT_BACKEND",
    "تينانت_ستشيماس_سيليري_تيست_اب_سيليري_إعداد_سيليري_نتيجة_بيرسيستينت": "tenant_schemas_celery.test_app.CeleryConfig.CELERY_RESULT_PERSISTENT",
}

IMPORT_MODULES = ['tenant_schemas_celery', 'tenant_schemas_celery.app', 'tenant_schemas_celery.app_test', 'tenant_schemas_celery.cache', 'tenant_schemas_celery.registry', 'tenant_schemas_celery.task', 'tenant_schemas_celery.test_app']
IMPORT_CHECK = r"(?<![\w.])(?:tenant_schemas_celery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TENANT_SCHEMAS_CELERY_HELP = [
    "# tenant_schemas_celery - مكتبة tenant_schemas_celery للغة APL",
]

_TENANT_SCHEMAS_CELERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tenant_schemas_celery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TENANT_SCHEMAS_CELERY_CONSTS:
        return TENANT_SCHEMAS_CELERY_CONSTS[word]
    if word in TENANT_SCHEMAS_CELERY_FUNCS:
        return TENANT_SCHEMAS_CELERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TENANT_SCHEMAS_CELERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TENANT_SCHEMAS_CELERY_TOKEN.sub(_tenant_schemas_celery_replace, text)
