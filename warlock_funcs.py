"""مولّد تلقائياً — مكتبة warlock لـ APL.

مكتبة warlock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية warlock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WARLOCK_FUNCS = {
    "وارلوك_كور_موديل_فاكتوري": "warlock.core.model_factory",
    "وارلوك_موديل_موديل": "warlock.model.Model",
    "وارلوك_موديل_موديل_اسحب": "warlock.model.Model.pop",
    "وارلوك_موديل_موديل_اسحب_عنصراً": "warlock.model.Model.popitem",
    "وارلوك_موديل_موديل_امسح": "warlock.model.Model.clear",
    "وارلوك_موديل_موديل_انسخ": "warlock.model.Model.copy",
    "وارلوك_موديل_موديل_حدّث": "warlock.model.Model.update",
    "وارلوك_موديل_موديل_عناصر": "warlock.model.Model.items",
    "وارلوك_موديل_موديل_فاليدات": "warlock.model.Model.validate",
    "وارلوك_موديل_موديل_قيم": "warlock.model.Model.values",
    "وارلوك_يكسيبتيونس_فاليداتيون_خطأ": "warlock.exceptions.ValidationError",
    "وارلوك_يكسيبتيونس_ينفاليد_وبيراتيون": "warlock.exceptions.InvalidOperation",
}

WARLOCK_CONSTS = {
}

IMPORT_MODULES = ['warlock', 'warlock.core', 'warlock.exceptions', 'warlock.model']
IMPORT_CHECK = r"(?<![\w.])(?:warlock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WARLOCK_HELP = [
    "# warlock - مكتبة warlock للغة APL",
]

_WARLOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _warlock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WARLOCK_CONSTS:
        return WARLOCK_CONSTS[word]
    if word in WARLOCK_FUNCS:
        return WARLOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WARLOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WARLOCK_TOKEN.sub(_warlock_replace, text)
