"""مولّد تلقائياً — مكتبة nn3d لـ APL.

مكتبة nn3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nn3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NN3D_FUNCS = {
    "ن_3_د_انتظار": "nn3d.wait",
    "ن_3_د_ستشيما_باك_اري": "nn3d.schema.pack_array",
    "ن_3_د_ستشيما_باك_ف_32": "nn3d.schema.pack_f32",
    "ن_3_د_ستشيما_جراف": "nn3d.schema.graph",
    "ن_3_د_ستشيما_جمّع": "nn3d.schema.group",
    "ن_3_د_ستشيما_فاليدات": "nn3d.schema.validate",
    "ن_3_د_ستشيما_فرام": "nn3d.schema.frame",
    "ن_3_د_ستشيما_لير": "nn3d.schema.layer",
    "ن_3_د_ستشيما_يدج": "nn3d.schema.edge",
    "ن_3_د_سيرفير_سيرفير": "nn3d.server.Server",
    "ن_3_د_سيرفير_سيرفير_أغلق": "nn3d.server.Server.close",
    "ن_3_د_سيرفير_سيرفير_افتح_بروسير": "nn3d.server.Server.open_browser",
    "ن_3_د_سيرفير_سيرفير_انتظار": "nn3d.server.Server.wait",
    "ن_3_د_سيرفير_سيرفير_بوش": "nn3d.server.Server.push",
    "ن_3_د_سيرفير_سيرفير_ضبط_جراف": "nn3d.server.Server.set_graph",
    "ن_3_د_شو": "nn3d.show",
    "ن_3_د_عرض": "nn3d.View",
    "ن_3_د_عرض_أغلق": "nn3d.View.close",
    "ن_3_د_عرض_افتح_بروسير": "nn3d.View.open_browser",
    "ن_3_د_عرض_انتظار": "nn3d.View.wait",
    "ن_3_د_عرض_حدّث": "nn3d.View.update",
    "ن_3_د_كيراس_ادابتير_اكتيفاتيون_تاب": "nn3d.keras_adapter.ActivationTap",
    "ن_3_د_كيراس_ادابتير_اكتيفاتيون_تاب_اقرأ": "nn3d.keras_adapter.ActivationTap.read",
    "ن_3_د_كيراس_ادابتير_بويلد_جراف": "nn3d.keras_adapter.build_graph",
}

NN3D_CONSTS = {
    "ن_3_د_ستشيما_افتراضي_MAX_نيورونس": "nn3d.schema.DEFAULT_MAX_NEURONS",
    "ن_3_د_ستشيما_ستشيما_فيرسيون": "nn3d.schema.SCHEMA_VERSION",
}

IMPORT_MODULES = ['nn3d', 'nn3d.keras_adapter', 'nn3d.schema', 'nn3d.server']
IMPORT_CHECK = r"(?<![\w.])(?:nn3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NN3D_HELP = [
    "# nn3d - مكتبة nn3d للغة APL",
]

_NN3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nn3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NN3D_CONSTS:
        return NN3D_CONSTS[word]
    if word in NN3D_FUNCS:
        return NN3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NN3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NN3D_TOKEN.sub(_nn3d_replace, text)
