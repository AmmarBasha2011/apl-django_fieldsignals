"""مولّد تلقائياً — مكتبة django_fieldsignals لـ APL.

مكتبة fieldsignals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fieldsignals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_FIELDSIGNALS_FUNCS = {
    "فيلدسيجنالس_سيجنالس_بر_ساف_تشانجيد_سيجنال": "fieldsignals.signals.PreSaveChangedSignal",
    "فيلدسيجنالس_سيجنالس_بر_ساف_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس": "fieldsignals.signals.PreSaveChangedSignal.connect_source_signals",
    "فيلدسيجنالس_سيجنالس_بوست_ساف_تشانجيد_سيجنال": "fieldsignals.signals.PostSaveChangedSignal",
    "فيلدسيجنالس_سيجنالس_بوست_ساف_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس": "fieldsignals.signals.PostSaveChangedSignal.connect_source_signals",
    "فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال": "fieldsignals.signals.ChangedSignal",
    "فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_جلب_اند_حدّث_تشانجيد_فيلدس": "fieldsignals.signals.ChangedSignal.get_and_update_changed_fields",
    "فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_كونيكت": "fieldsignals.signals.ChangedSignal.connect",
    "فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس": "fieldsignals.signals.ChangedSignal.connect_source_signals",
}

DJANGO_FIELDSIGNALS_CONSTS = {
    "فيلدسيجنالس_سيجنالس_TYPE_تشيكينج": "fieldsignals.signals.TYPE_CHECKING",
}

IMPORT_MODULES = ['fieldsignals', 'fieldsignals.signals']
IMPORT_CHECK = r"(?<![\w.])(?:fieldsignals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_FIELDSIGNALS_HELP = [
    "# django_fieldsignals - مكتبة fieldsignals للغة APL",
]

_DJANGO_FIELDSIGNALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_fieldsignals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_FIELDSIGNALS_CONSTS:
        return DJANGO_FIELDSIGNALS_CONSTS[word]
    if word in DJANGO_FIELDSIGNALS_FUNCS:
        return DJANGO_FIELDSIGNALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_FIELDSIGNALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_FIELDSIGNALS_TOKEN.sub(_django_fieldsignals_replace, text)
